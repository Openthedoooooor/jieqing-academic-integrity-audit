#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bo Huang (黄波) Complete Self-Contained Forensic Evidence Package Builder
Designed specifically for independent third-party AI blind verification & replication.

Output Directory:
  d:\coding\论文审查\黄波全部造假证据包_独立AI复核\
"""

import csv
import glob
import json
import os
import re
import shutil
import subprocess
import urllib.request
import urllib.error
from datetime import datetime

os.environ["OMP_NUM_THREADS"] = "1"

ROOT = r"d:\coding\论文审查"
OUT_ROOT = os.path.join(ROOT, "黄波全部造假证据包_独立AI复核")
DL_ROOT = os.path.join(ROOT, "data", "bohuang_campus_downloads")
REP_ROOT = os.path.join(ROOT, "reports")
os.makedirs(OUT_ROOT, exist_ok=True)

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)


def http_download(url, dst_path, min_bytes=2000, expect_pdf=False, expect_xlsx=False, timeout=45):
    if os.path.exists(dst_path) and os.path.getsize(dst_path) >= min_bytes:
        return True, f"cached ({os.path.getsize(dst_path)} B)"
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = resp.read()
        if len(data) < min_bytes:
            return False, f"too_small ({len(data)} B)"
        if expect_pdf and not data[:5].startswith(b"%PDF-"):
            return False, f"not_pdf (head={data[:24]!r})"
        if expect_xlsx and not data[:2].startswith(b"PK"):
            return False, f"not_xlsx (head={data[:24]!r})"
        os.makedirs(os.path.dirname(dst_path), exist_ok=True)
        with open(dst_path, "wb") as f:
            f.write(data)
        return True, f"http_ok ({len(data)} B)"
    except Exception as e:
        return False, f"http_err: {str(e)[:90]}"


def scp_download(host_port, remote_path, dst_path, min_bytes=2000):
    if os.path.exists(dst_path) and os.path.getsize(dst_path) >= min_bytes:
        return True, f"cached ({os.path.getsize(dst_path)} B)"
    os.makedirs(os.path.dirname(dst_path), exist_ok=True)
    cmd = [
        "scp", "-o", "ServerAliveInterval=5", "-o", "BatchMode=yes",
        "-P", str(host_port), f"auditor@remote-host:{remote_path}", dst_path
    ]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        if r.returncode == 0 and os.path.exists(dst_path) and os.path.getsize(dst_path) >= min_bytes:
            return True, f"scp_ok ({os.path.getsize(dst_path)} B)"
        return False, f"scp_err: {(r.stderr or r.stdout)[:120]}"
    except Exception as e:
        return False, f"scp_exc: {str(e)[:90]}"


def copy_local(src_path, dst_path):
    if not os.path.exists(src_path):
        return False, f"missing_local: {src_path}"
    os.makedirs(os.path.dirname(dst_path), exist_ok=True)
    if not os.path.exists(dst_path) or os.path.getsize(dst_path) != os.path.getsize(src_path):
        shutil.copy2(src_path, dst_path)
    return True, f"local_copy ({os.path.getsize(dst_path)} B)"


def springer_esm_url(doi, filename):
    slug = doi.split("/", 1)[1]
    return f"https://static-content.springer.com/esm/art%3A10.1038%2F{slug}/MediaObjects/{filename}"


def load_detailed_evidence():
    """Load full verbatim details from all BH / C107 / C131 source reports."""
    details = {}
    # C107
    c107_p = glob.glob(os.path.join(REP_ROOT, "cluster_C107*", "*summary.json"))
    if c107_p:
        d = json.load(open(c107_p[0], encoding="utf-8-sig"))
        for v in d.values():
            if isinstance(v, list):
                for it in v:
                    if isinstance(it, dict) and str(it.get("pmid")) == "41826762":
                        details["41826762"] = it
    # C131
    c131_csv = os.path.join(REP_ROOT, "cluster_C131_bohuang_amu_tju_dmu", "verified_new_hits.csv")
    if os.path.exists(c131_csv):
        for r in csv.DictReader(open(c131_csv, encoding="utf-8-sig")):
            if r.get("pmid"):
                details[r["pmid"]] = r
    # BH1, BH2, BH3, BH4, BH6, BH8, BH9, BH10, BH12, BH_GPU
    for rel in [
        r"special_BH1_bohuang_career_lineage\verified_new_hits.csv",
        r"special_BH2_mentors_tongji_lineage\verified_new_hits.csv",
        r"special_BH3_disciples_labs\verified_new_hits.csv",
        r"special_BH4_image_blast_vector\verified_new_hits.csv",
        r"special_BH6_campus_nonoa\verified_new_hits.csv",
        r"special_BH8_wave1_flagships\verified_new_hits.csv",
        r"special_BH9_primers_w2_moesm\verified_new_hits.csv",
        r"special_BH10_wave2_sd_mendeley_aacr\verified_new_hits.csv",
        r"special_BH12_wave3_oup_acs\verified_new_hits.csv",
        r"special_BH_gpu_image_nonoa\verified_new_hits.csv",
    ]:
        fp = os.path.join(REP_ROOT, rel)
        if not os.path.exists(fp):
            continue
        for r in csv.DictReader(open(fp, encoding="utf-8-sig")):
            key = (r.get("doi") or r.get("paper_doi") or r.get("pmid") or "").strip().lower()
            if key:
                details.setdefault(key, [])
                if isinstance(details[key], list):
                    details[key].append({"source": os.path.dirname(rel), **r})
    # BH10 summary JSON has full exact sequences!
    bh10_json = os.path.join(REP_ROOT, "special_BH10_wave2_sd_mendeley_aacr", "special_BH10_summary.json")
    if os.path.exists(bh10_json):
        d10 = json.load(open(bh10_json, encoding="utf-8-sig"))
        for h in d10.get("hits", []):
            k = (h.get("paper_doi") or "").strip().lower()
            details.setdefault(f"bh10::{k}", []).append(h)
    return details


# ---------------------------------------------------------------------------
# All 21 Bo Huang Direct Unretracted Flagship L1 Papers — Exact Asset Manifest
# ---------------------------------------------------------------------------
PAPERS_21 = [
    {
        "num": "01",
        "folder": "01_2026_NatBiomedEng_PMID42919905",
        "hit_uid": "BH-DIR-01",
        "year": 2026,
        "publisher": "Springer Nature",
        "journal": "Nature Biomedical Engineering",
        "pmid": "42919905",
        "pmcid": "",
        "doi": "10.1038/s41551-026-01795-4",
        "role": "Last / Corresponding",
        "first_author_creator": "Yue Liang (creator='梁悦')",
        "modality": "Source Data Excel",
        "notice_status": "未撤稿 / 零勘误",
        "nature_pdf_slug": "s41551-026-01795-4",
        "springer_moesm": ["41551_2026_1795_MOESM8_ESM.xlsx"],
        "r2_fallback": [("/home/auditor/audit_BH1_bohuang_career/downloads/42919905/41551_2026_1795_MOESM8_ESM.xlsx", "数据_41551_2026_1795_MOESM8_ESM.xlsx")],
        "short_desc": "MOESM8 Fig. 6a Cytosol 全部 6/6 时间点零公式 (<f>=0) 恒定倍乘 0.913839×/1.040891×（CV=2.6×10⁻⁷，而同表 Nucleus 离散度松弛 420,000 倍），core.xml creator='梁悦'。",
        "verify_steps": [
            "1. 解压 `数据_41551_2026_1795_MOESM8_ESM.xlsx`（本质为 ZIP），检查 `xl/worksheets/*.xml` 中 `<f>` 公式标签数量必须为 `0`（零公式），并核验 `docProps/core.xml` 中 `dc:creator` 为 `梁悦`。",
            "2. 读取 `Fig. 6a` 工作表中 Cytosol 与 Nucleus 组全部 6 个时间点数据，计算两两列间比值及变异系数 (CV)。",
            "3. 独立核验 Cytosol 组 6/6 时间点是否精确满足恒定倍乘 `0.913839×` / `1.040891×`（CV ≈ `2.6×10⁻⁷`），而同表 Nucleus 组离散度是否大 ~420,000 倍。",
        ],
    },
    {
        "num": "02",
        "folder": "02_2026_NatChemBiol_PMID41826762",
        "hit_uid": "BH-DIR-02",
        "year": 2026,
        "publisher": "Springer Nature",
        "journal": "Nature Chemical Biology",
        "pmid": "41826762",
        "pmcid": "",
        "doi": "10.1038/s41589-026-02161-w",
        "role": "Last / Corresponding (17/17)",
        "first_author_creator": "Nannan Zhou (周楠楠)",
        "modality": "Source Data Excel",
        "notice_status": "未撤稿 / 零勘误",
        "nature_pdf_slug": "s41589-026-02161-w",
        "springer_moesm": ["41589_2026_2161_MOESM11_ESM.xlsx", "41589_2026_2161_MOESM27_ESM.xlsx"],
        "short_desc": "四重零公式 (<f>=0) 合成：(1) MOESM11::Figure 6b WT 组每天为 Excel 拖拽等差数列（+25.003/+34.003/+45.003/+55.003），IDO1 KO1/KO2 为 WT 叠加整百/整十常数（+100..+840）且 3 位小数尾数 100% 锁定；(2) Figure 6a 1-MT 组整块复制平移自 Fig 6b；(3) Fig 6a Vehicle Days 13-15 突降 2 位键盘小数（641.23, 581.23...）；(4) MOESM27::Extended Data Fig. 9g H3:H27 = 1.154 × F3:F27（25/25 行零公式）。",
        "verify_steps": [
            "1. 检查 `数据_41589_2026_2161_MOESM11_ESM.xlsx` 与 `数据_41589_2026_2161_MOESM27_ESM.xlsx` 的原始 OOXML `<f>` 公式数是否为 `0`。",
            "2. 在 `MOESM11::Figure 6b` 检查 WT 组每一天的 6 只小鼠数值相邻差值，验证是否精确等于 `+25.003/+34.003/+45.003/+55.003`（如 Day 18: `942, 997.003, 1052.006, 1107.009, 1162.012, 1217.015`），并计算 `IDO1 KO1 - WT` 与 `IDO1 KO2 - WT` 差值是否为精确整十/整百常数。",
            "3. 比对 `MOESM11::Figure 6a` 中 `Y:AD` 列与 `Figure 6b` 对应日期，及 `C9:G10` 键盘小数序列。",
            "4. 在 `MOESM27::Extended data Fig.9g` 计算 `H3:H27 / F3:F27` 全部 25 行比值，验证是否全部落在 `1.1539998–1.1540002`（`max|H - 1.154*F| <= 0.00081`）。",
        ],
    },
    {
        "num": "03",
        "folder": "03_2026_ProteinCell_PMID41259014",
        "hit_uid": "BH-DIR-03",
        "year": 2026,
        "publisher": "Oxford Univ Press",
        "journal": "Protein & Cell",
        "pmid": "41259014",
        "pmcid": "PMC13161473",
        "doi": "10.1093/procel/pwaf100",
        "role": "Last / Corresponding",
        "first_author_creator": "Bo Huang Lab (CAMS IBMS)",
        "modality": "Primer/siRNA BLAST",
        "notice_status": "未撤稿 / 零勘误",
        "pmc_xml_id": "PMC13161473",
        "r1_scp": [
            ("/home/auditor/audit_BH12_wave3_oup_acs/PMC13161473/pwaf100_supplementary_data.pdf", "数据_pwaf100_supplementary_data.pdf"),
            ("/home/auditor/audit_BH12_wave3_oup_acs/PMC13161473/PMC13161473_ncbi.xml", "原文_PMC13161473_全文XML.xml"),
        ],
        "local_proofs": [
            (r"reports\special_BH12_wave3_oup_acs\evidence\pwaf100_table_S5_primers.jpg", "证据图_TableS5_primers.jpg"),
            (r"reports\special_BH12_wave3_oup_acs\evidence\pwaf100_table_S3_siRNA.jpg", "证据图_TableS3_siRNA.jpg"),
        ],
        "short_desc": "三重序列错误：Table S3 hTPC1 #2 siRNA 错靶 TPCN2；Table S5 h-β-actin 引物错靶 ACTN1 (211 bp)；论文标题核心基因 h-Siglec-15 引物实为小鼠 Siglec15 (80 bp, 0-mm)。",
        "verify_steps": [
            "1. 打开 `数据_pwaf100_supplementary_data.pdf`（及 `证据图_TableS3_siRNA.jpg`、`证据图_TableS5_primers.jpg`），直接核对原始表格中的 `hTPC1 #2 siRNA`、`h-β-actin` 及 `h-Siglec-15` 碱基序列。",
            "2. 使用 NCBI Primer-BLAST / BLASTN 对人（RefSeq RNA, taxid:9606）与小鼠（taxid:10090）分别独立比对：",
            "   - 验证 `h-Siglec-15` 引物对是否为 0-mm 小鼠 `Siglec15`（80 bp），而非人类 `SIGLEC15`；",
            "   - 验证 `h-β-actin` 引物对是否 0-mm 扩增人类 `ACTN1`（211 bp），而非 `ACTB`；",
            "   - 验证 `hTPC1 #2` siRNA 序列是否精确靶向 `TPCN2` 而非 `TPCN1`。",
        ],
    },
    {
        "num": "04",
        "folder": "04_2025_SciTranslMed_adr4458",
        "hit_uid": "BH-DIR-04",
        "year": 2025,
        "publisher": "AAAS (Science Family)",
        "journal": "Science Translational Medicine",
        "pmid": "40106635",
        "pmcid": "",
        "doi": "10.1126/scitranslmed.adr4458",
        "role": "Co-Corresponding / Last (w/ Ke Tang)",
        "first_author_creator": "Shuya Lu (creator='Shuya Lu')",
        "modality": "Dual: Source Data Excel + Primer BLAST",
        "notice_status": "未撤稿 / 零勘误",
        "local_files": [
            (r"data\bohuang_campus_downloads\wave1_browser\scitranslmed.adr4458_sm.pdf", "数据_scitranslmed.adr4458_sm.pdf"),
            (r"data\bohuang_campus_downloads\wave1_browser\unpacked\scitranslmed.adr4458_data_files_s1_to_s3\adr4458_data_file_s1.xlsx", "数据_adr4458_data_file_s1.xlsx"),
            (r"data\bohuang_campus_downloads\wave1_browser\unpacked\scitranslmed.adr4458_data_files_s1_to_s3\adr4458_data_file_s2.xlsx", "数据_adr4458_data_file_s2.xlsx"),
            (r"data\bohuang_campus_downloads\wave1_browser\unpacked\scitranslmed.adr4458_data_files_s1_to_s3\adr4458_data_file_s3.pdf", "数据_adr4458_data_file_s3.pdf"),
            (r"reports\special_BH8_wave1_flagships\evidence\adr4458_Fig5E_proof.jpg", "证据图_adr4458_Fig5E_proof.jpg"),
        ],
        "short_desc": "双模态吸烟枪：(A) Data File S1 (`Fig5`, `<f>=0`, `creator='Shuya Lu'`) 中 Fig. 5E ECAR/OCR 存在 100/120 精确对称中点、15/15 精确 +10.00000 平移 (`SMP rep1 === MEAN(Ctrl1,Ctrl2)+10`) 与 5/5 精确 ±1/±2/±3 整数微扰；(B) `scitranslmed.adr4458_sm.pdf` 补充引物表两对 RT-qPCR 引物完全错基因（Mouse Ifng→Ifnb1，Mouse Tgfb→Tgfbr2）。",
        "verify_steps": [
            "1. 检查 `数据_adr4458_data_file_s1.xlsx`（`Fig5` 工作表，ECAR rows 3–17 & OCR rows 20–34）的 `<f>` 公式数为 `0`，核验 `docProps/core.xml` 创建者为 `Shuya Lu`。",
            "2. 独立计算每组三复孔是否满足精确算术中点 `b = (a+c)/2`（验证 100/120 精确中点），并验证 `SMP rep1 - MEAN(Ctrl rep1, Ctrl rep2)` 在全部 15 个时间点是否精确等于 `+10.00000`。",
            "3. 打开 `数据_scitranslmed.adr4458_sm.pdf` 的引物表，提取宣称 `Mouse Ifng` 与 `Mouse Tgfb` 的正反向引物序列，独立运行 NCBI BLASTN 验证其实际扩增 `Ifnb1` 与 `Tgfbr2`。",
        ],
    },
    {
        "num": "05",
        "folder": "05_2025_Immunity_2025_07_018",
        "hit_uid": "BH-DIR-05",
        "year": 2025,
        "publisher": "Cell Press (Elsevier)",
        "journal": "Immunity",
        "pmid": "40803316",
        "pmcid": "",
        "doi": "10.1016/j.immuni.2025.07.018",
        "role": "Last / Corresponding",
        "first_author_creator": "Bo Huang Lab (CAMS IBMS)",
        "modality": "Primer BLAST",
        "notice_status": "未撤稿 / 零勘误",
        "r1_scp": [
            ("/home/auditor/audit_BH10_wave2_sd_mendeley_aacr/raw/immuni2025_mmc4.pdf", "原文与数据_immuni2025_FullArticle_and_SI_mmc4.pdf"),
        ],
        "short_desc": "Key Resources Table (p.21 / p.e4) 双重高危引物错误：(1) 宣称 `human NANOG` 的引物对实为邻近不同基因 `human NANOGNB` (NM_001145465.1, 76 bp, 0-mm；对 NANOG 无扩增)；(2) 宣称 `hGapdh` 的引物实为小鼠睾丸特异基因 `Mus musculus Gapdhs` (213 bp, 0-mm)。",
        "verify_steps": [
            "1. 打开 `原文与数据_immuni2025_FullArticle_and_SI_mmc4.pdf` 第 21 页（STAR Methods Key Resources Table p.e4），核验原文印制的 `human NANOG` 与 `hGapdh` 引物序列。",
            "2. 对 `NANOG` (`F: TCCCGAGAAAAGATTAGTCAGCA`, `R: AGTGGGGCACCTGTTTAACTT`) 运行 NCBI Primer-BLAST，验证其 0-mm 扩增人 `NANOGNB`（76 bp）而非 `NANOG`（`NM_024865.4` 错配 9/7 bp）。",
            "3. 对 `hGapdh` 引物运行 NCBI Primer-BLAST（人 vs 小鼠），验证其 0-mm 扩增小鼠 `Gapdhs`（213 bp）。",
        ],
    },
    {
        "num": "06",
        "folder": "06_2024_NatCellBiol_PMID39261719",
        "hit_uid": "BH-DIR-06",
        "year": 2024,
        "publisher": "Springer Nature",
        "journal": "Nature Cell Biology",
        "pmid": "39261719",
        "pmcid": "",
        "doi": "10.1038/s41556-024-01503-x",
        "role": "Last / Corresponding",
        "first_author_creator": "Huafeng Zhang (creator='zhang huafeng')",
        "modality": "Source Data Excel",
        "notice_status": "未撤稿 / 零勘误",
        "nature_pdf_slug": "s41556-024-01503-x",
        "springer_moesm": [
            "41556_2024_1503_MOESM2_ESM.xlsx",
            "41556_2024_1503_MOESM3_ESM.xlsx",
            "41556_2024_1503_MOESM4_ESM.xlsx",
            "41556_2024_1503_MOESM5_ESM.xlsx",
            "41556_2024_1503_MOESM6_ESM.xlsx",
            "41556_2024_1503_MOESM7_ESM.xlsx",
            "41556_2024_1503_MOESM8_ESM.xlsx",
            "41556_2024_1503_MOESM9_ESM.xlsx",
        ],
        "r2_fallback": [
            (f"/home/auditor/audit_BH1_bohuang_career/downloads/39261719/41556_2024_1503_MOESM{i}_ESM.xlsx", f"数据_41556_2024_1503_MOESM{i}_ESM.xlsx")
            for i in range(2, 10)
        ],
        "short_desc": "跨 8 份工作簿 (<f>=0, creator='zhang huafeng') 检出 122/1,607 (7.59%) 组精确 [M-δ, M, M+δ] 对称中点三复孔 (p=8.15×10⁻³⁵)；其中 MOESM2 Fig. 1p+1q 达 10/11 行 (p=1.81×10⁻¹⁴)，且三复孔正负号交替翻转彻底排除 Mean±SD 格式误报。",
        "verify_steps": [
            "1. 检查全部 8 份 `数据_41556_2024_1503_MOESM*_ESM.xlsx` 的 OOXML `<f>` 标签是否为 `0`，并核验 `docProps/core.xml` 中 `dc:creator='zhang huafeng'`。",
            "2. 扫描每份工作簿的所有连续三复孔 `(x1, x2, x3)`，统计满足任意排列精确中点 `max+min = 2*mid`（误差 `<1e-9`）的比例，重点核验 `MOESM2` 中 `Fig. 1p` 和 `Fig. 1q`（10/11 行精确中点）。",
            "3. 检查中点在三复孔中的位置并非固定在中间列（排除 `Mean, Mean-SD, Mean+SD` 良性汇总列）。",
        ],
    },
    {
        "num": "07",
        "folder": "07_2024_NatImmunol_PMID38263463",
        "hit_uid": "BH-DIR-07",
        "year": 2024,
        "publisher": "Springer Nature",
        "journal": "Nature Immunology",
        "pmid": "38263463",
        "pmcid": "PMC10907288",
        "doi": "10.1038/s41590-023-01738-0",
        "role": "Last / Corresponding (19/19)",
        "first_author_creator": "Bo Huang Lab (CAMS IBMS)",
        "modality": "Source Data Excel",
        "notice_status": "未撤稿 / 零勘误",
        "nature_pdf_slug": "s41590-023-01738-0",
        "springer_moesm": ["41590_2023_1738_MOESM8_ESM.xlsx"],
        "pmc_xml_id": "PMC10907288",
        "short_desc": "MOESM8 Fig. 4f (OVA-B16 肿瘤体积, <f>=0)：Vehicle 组 8/8 只小鼠 Day 7→9 增量精确等于 +90.000000000 mm³，LC 组 7/8 只小鼠 Day 15→17 增量精确等于 +300.000000 mm³，完整保留小数点后 6–9 位随机尾数，在真实游标卡尺测量下物理上不可能。",
        "verify_steps": [
            "1. 检查 `数据_41590_2023_1738_MOESM8_ESM.xlsx` 中 `Fig. 4f` 工作表的 `<f>` 公式数是否为 `0`。",
            "2. 计算 Vehicle 组 8 只小鼠 `Day 9 - Day 7` 及 LC 组 8 只小鼠 `Day 17 - Day 15` 的精确浮点差值（保留 9 位小数）。",
            "3. 验证是否分别精确等于 `90.000000000`（8/8 只）与 `300.000000`（7/8 只），同时保留长达 6–9 位的原始随机小数尾数。",
        ],
    },
    {
        "num": "08",
        "folder": "08_2023_JCI_PMID38099490",
        "hit_uid": "BH-DIR-08",
        "year": 2023,
        "publisher": "JCI (ASCI)",
        "journal": "Journal of Clinical Investigation",
        "pmid": "38099490",
        "pmcid": "PMC10721154",
        "doi": "10.1172/jci170753",
        "role": "Last / Corresponding (15/15)",
        "first_author_creator": "Nannan Zhou (creator='周楠楠')",
        "modality": "Source Data Excel",
        "notice_status": "未撤稿 / 零勘误",
        "local_files": [
            (r"data\bohuang_campus_downloads\38099490_10.1172_jci170753\pdf.pdf", "原文_JCI170753_main.pdf"),
            (r"data\bohuang_campus_downloads\38099490_10.1172_jci170753\JCI170753.sdval.xlsx", "数据_JCI170753.sdval.xlsx"),
            (r"data\bohuang_campus_downloads\38099490_10.1172_jci170753\JCI170753_supp.pdf", "数据_JCI170753_supp.pdf"),
        ],
        "short_desc": "JCI170753.sdval.xlsx (<f>=0, creator='周楠楠') 四重铁证：S7L 与 S7M 20/20 单元格逐位克隆、5/5 精确 ±100.0000000 平移、28/28 保留 10 位小数的精确对称中点、以及 7 位小数键盘敲击序列。",
        "verify_steps": [
            "1. 检查 `数据_JCI170753.sdval.xlsx` 的 `<f>` 公式数为 `0` 及 `docProps/core.xml` 中 `dc:creator='周楠楠'`。",
            "2. 核验 `S7L` 与 `S7M` 面板是否存在 20/20 完全克隆，并核查 ±100.0000000 精确平移行。",
            "3. 扫描所有三复孔，验证 28/28 保留 10 位小数的精确对称中点及 7 位小数键盘顺手敲击序列。",
        ],
    },
    {
        "num": "09",
        "folder": "09_2023_NatImmunol_PMID36471170",
        "hit_uid": "BH-DIR-09",
        "year": 2023,
        "publisher": "Springer Nature",
        "journal": "Nature Immunology",
        "pmid": "36471170",
        "pmcid": "",
        "doi": "10.1038/s41590-022-01365-1",
        "role": "Last / Corresponding (15/15)",
        "first_author_creator": "Bo Huang Lab (CAMS IBMS)",
        "modality": "Source Data Excel",
        "notice_status": "未撤稿 / 零勘误",
        "nature_pdf_slug": "s41590-022-01365-1",
        "springer_moesm": [
            "41590_2022_1365_MOESM21_ESM.xlsx",
            "41590_2022_1365_MOESM12_ESM.xlsx",
            "41590_2022_1365_MOESM3_ESM.xlsx",
        ],
        "short_desc": "4 份工作簿零公式 (<f>=0) 系统性合成：MOESM21 5b Cit(m+1)/Arg-succ(m+1) 6/6 精确 +3.000000000 平移与 Urea(m+1) +1.5/+1.4/+1.0 平移；MOESM21 5c 8/8 原始峰面积跨 Cit(m+3)/Cit(m+2) 逐位一致；MOESM12 6d Orn vs Urea 6/6 整数平移 (-7,+10,+2,-13,-14,-25) 保留 8 位小数；MOESM3 1i/1j 9/15 尾数锁定平移。",
        "verify_steps": [
            "1. 检查 `MOESM21`、`MOESM12`、`MOESM3` 的 `<f>` 公式数均为 `0`。",
            "2. 在 `MOESM21` 核验 `5b` 中 `Cit(m+1)` / `Arg-succ(m+1)` 的 6/6 精确 `+3.000000000` 平移，及 `5c` 中 `Cit(m+3)` 与 `Cit(m+2)` 8/8 原始峰面积比特级一致。",
            "3. 在 `MOESM12` 核验 `6d` 中 `Orn` 与 `Urea` 的 6/6 精确整数平移 (`-7,+10,+2,-13,-14,-25`) 是否完整保留 8 位小数。",
        ],
    },
    {
        "num": "10",
        "folder": "10_2023_NatImmunol_PMID37919525",
        "hit_uid": "BH-DIR-10",
        "year": 2023,
        "publisher": "Springer Nature",
        "journal": "Nature Immunology",
        "pmid": "37919525",
        "pmcid": "PMC10681900",
        "doi": "10.1038/s41590-023-01662-3",
        "role": "Co-Last / Corresponding (w/ Xiaohui Zhang)",
        "first_author_creator": "Bo Huang Lab (co-authors: Huafeng Zhang, Ke Tang, Jingwei Ma)",
        "modality": "Primer BLAST",
        "notice_status": "半修补勘误（2023-12 勘误仅修 Fig 1c/2d，未修复 supp table9）",
        "nature_pdf_slug": "s41590-023-01662-3",
        "springer_moesm": ["41590_2023_1662_MOESM2_ESM.xlsx"],
        "r2_fallback": [("/home/auditor/audit_BH1_bohuang_career/downloads/37919525/41590_2023_1662_MOESM2_ESM.xlsx", "数据_41590_2023_1662_MOESM2_ESM.xlsx")],
        "pmc_xml_id": "PMC10681900",
        "short_desc": "MOESM2::supp table9 声称小鼠 Fli1 RT-qPCR 引物对实为跨基因嵌合对：正向 (5'-ATGGACGGGACTATTAAGGAGG-3') 22/22 匹配 Fli1，反向 21/21 匹配另一不同基因 Runx1，物理上无法扩增目标基因；2023年12月已发表勘误 (10.1038/s41590-023-01699-4) 未修复该表。",
        "verify_steps": [
            "1. 打开 `数据_41590_2023_1662_MOESM2_ESM.xlsx` 的 `supp table9` 工作表，定位小鼠 `Fli1` 正反向引物行。",
            "2. 对正反向引物分别运行小鼠 RefSeq RNA BLASTN，验证正向 22/22 匹配 `Fli1` 而反向 21/21 精确匹配 `Runx1`（位于不同染色体，无法 PCR 扩增）。",
        ],
    },
    {
        "num": "11",
        "folder": "11_2022_NatCellBiol_PMID35292781",
        "hit_uid": "BH-DIR-11",
        "year": 2022,
        "publisher": "Springer Nature",
        "journal": "Nature Cell Biology",
        "pmid": "35292781",
        "pmcid": "PMC8924000",
        "doi": "10.1038/s41556-022-00857-4",
        "role": "Last / Corresponding (16/16)",
        "first_author_creator": "Bo Huang Lab (CAMS IBMS)",
        "modality": "Source Data Excel",
        "notice_status": "未撤稿 / 零勘误",
        "nature_pdf_slug": "s41556-022-00857-4",
        "springer_moesm": ["41556_2022_857_MOESM15_ESM.xlsx"],
        "pmc_xml_id": "PMC8924000",
        "short_desc": "MOESM15 Figure S2e (Viable cell%, SGCTR, <f>=0)：Lysate+ DMH 组 (102.3514, 94.2973, 98.3514) 精确等于 Lysate- PBS 组 (101.3514, 97.2973, 101.3514) 经手动 +1.0000 / -3.0000 / -3.0000 修改而成，完整保留 4 位小数尾数并破坏原始 `100/74` 细胞计数量化网格。",
        "verify_steps": [
            "1. 检查 `数据_41556_2022_857_MOESM15_ESM.xlsx` 中 `Figure S2e` 的 `<f>` 公式数为 `0`。",
            "2. 计算 `Lysate+ DMH` 与 `Lysate- PBS` 三复孔逐项差值，验证是否精确为 `+1.0000, -3.0000, -3.0000` 且 4 位小数尾数（`.3514`, `.2973`, `.3514`）完全锁定；同时乘以 74 验证原组落入 `k/74` 整格而修改组破坏该物理网格。",
        ],
    },
    {
        "num": "12",
        "folder": "12_2021_NatImmunol_PMID33432230",
        "hit_uid": "BH-DIR-12",
        "year": 2021,
        "publisher": "Springer Nature",
        "journal": "Nature Immunology",
        "pmid": "33432230",
        "pmcid": "",
        "doi": "10.1038/s41590-020-00850-9",
        "role": "Last / Corresponding (27/27)",
        "first_author_creator": "Yuying Liu (刘玉英)",
        "modality": "Source Data Excel",
        "notice_status": "未撤稿 / 零勘误",
        "nature_pdf_slug": "s41590-020-00850-9",
        "springer_moesm": ["41590_2020_850_MOESM18_ESM.xlsx", "41590_2020_850_MOESM10_ESM.xlsx"],
        "r2_fallback": [
            ("/home/auditor/audit_BH1_bohuang_career/downloads/33432230/41590_2020_850_MOESM18_ESM.xlsx", "数据_41590_2020_850_MOESM18_ESM.xlsx"),
            ("/home/auditor/audit_BH1_bohuang_career/downloads/33432230/41590_2020_850_MOESM10_ESM.xlsx", "数据_41590_2020_850_MOESM10_ESM.xlsx"),
        ],
        "short_desc": "MOESM18 与 MOESM10 (<f>=0) 出现显著键盘倒序小数（`.54321/.65421/.65432`）、患者 P14→P18 精确 +600.00000 平移锁定 `.65432` 尾数，以及跨图完全复用 `1203.654`。",
        "verify_steps": [
            "1. 检查 `数据_41590_2020_850_MOESM18_ESM.xlsx` 与 `数据_41590_2020_850_MOESM10_ESM.xlsx` 的 `<f>` 公式数均为 `0`。",
            "2. 在两份工作簿中检索所有含 `.54321`、`.65421`、`.65432`、`.654` 的单元格，验证键盘倒序序列与 `P14→P18` 精确 `+600.00000` 平移以及跨图数值 `1203.654` 复用。",
        ],
    },
    {
        "num": "13",
        "folder": "13_2021_CancerRes_CAN210753",
        "hit_uid": "BH-DIR-13",
        "year": 2021,
        "publisher": "AACR",
        "journal": "Cancer Research",
        "pmid": "34503962",
        "pmcid": "",
        "doi": "10.1158/0008-5472.can-21-0753",
        "role": "Last / Corresponding",
        "first_author_creator": "Bo Huang Lab (CAMS IBMS)",
        "modality": "Primer BLAST",
        "notice_status": "未撤稿 / 零勘误",
        "r1_scp": [
            ("/home/auditor/audit_BH11_aacr_2005_2021/papers/0008-5472.can-21-0753.pdf", "原文_CancerRes2021_CAN-21-0753.pdf"),
            ("/home/auditor/audit_BH10_wave2_sd_mendeley_aacr/raw/figshare_6513639_can210753_supp.pdf", "数据_figshare_6513639_can210753_supp.pdf"),
            ("/home/auditor/audit_BH10_wave2_sd_mendeley_aacr/raw/figshare_6513639_can210753_methods.pdf", "数据_figshare_6513639_can210753_methods.pdf"),
        ],
        "short_desc": "补充方法表全部 5/5 标注为小鼠 (mouse) 干性基因 RT-qPCR 引物 (`Aldh1a1, Sox2, Nanog, Oct3/4, Klf4`) 经 NCBI RefSeq 比对均为 0-mm 人类 (`Homo sapiens`) 引物，小鼠中全部无有效扩增子。",
        "verify_steps": [
            "1. 打开 `数据_figshare_6513639_can210753_methods.pdf` 与 `数据_figshare_6513639_can210753_supp.pdf`，定位标注为小鼠 `Aldh1a1, Sox2, Nanog, Oct3/4, Klf4` 的 5 对引物序列。",
            "2. 对 5 对引物分别执行人 (`taxid:9606`) 与小鼠 (`taxid:10090`) NCBI Primer-BLAST，验证 5/5 均为 0-mm 人类特异扩增子且无法匹配小鼠目标基因。",
        ],
    },
    {
        "num": "14",
        "folder": "14_2020_NatCommun_PMID32286295",
        "hit_uid": "BH-DIR-14",
        "year": 2020,
        "publisher": "Springer Nature",
        "journal": "Nature Communications",
        "pmid": "32286295",
        "pmcid": "PMC7156451",
        "doi": "10.1038/s41467-020-15636-8",
        "role": "Last / Corresponding (19/19)",
        "first_author_creator": "Bo Huang Lab (CAMS IBMS)",
        "modality": "Source Data Excel",
        "notice_status": "未撤稿 / 零勘误",
        "nature_pdf_slug": "s41467-020-15636-8",
        "springer_moesm": ["41467_2020_15636_MOESM3_ESM.xlsx"],
        "pmc_xml_id": "PMC7156451",
        "short_desc": "MOESM3 (<f>=0) 跨 5 张工作表检出 39 组硬编码精确 [M-δ, M, M+δ] 对称三复孔（Figure 1: 5, Figure 4: 3, Figure 7: 16, Figure S3: 6, Figure S7: 9），含 Figure 1n 保留 5–6 位小数的精确对称（如 `30.45625±4.51452`, `9.1019415±0.1389085`, `p < 10⁻²⁰`）。",
        "verify_steps": [
            "1. 检查 `数据_41467_2020_15636_MOESM3_ESM.xlsx` 中 `<f>` 公式数是否为 `0`。",
            "2. 扫描 `Figure 1, Figure 4, Figure 7, Figure S3, Figure S7` 五张工作表中的全部三复孔，验证 39 组精确任意位置对称中点（特别核验 `Figure 1n` 5–6 位小数精确对称）。",
        ],
    },
    {
        "num": "15",
        "folder": "15_2020_CellMolImmunol_PMID31649305",
        "hit_uid": "BH-DIR-15",
        "year": 2020,
        "publisher": "Springer Nature",
        "journal": "Cellular & Molecular Immunology",
        "pmid": "31649305",
        "pmcid": "PMC7462939",
        "doi": "10.1038/s41423-019-0313-2",
        "role": "Last / Corresponding",
        "first_author_creator": "Bo Huang Lab (CAMS IBMS)",
        "modality": "Image Forensics (300-DPI Verified)",
        "notice_status": "未撤稿 / 零勘误",
        "local_files": [
            (r"data\bohuang_campus_downloads\31649305_10.1038_s41423-019-0313-2\31649305_main.pdf", "原文_31649305_main.pdf"),
            (r"reports\special_BH_gpu_image_nonoa\evidence\plate_03_PMID31649305_Fig6i_Con_vs_IgG.jpg", "证据图_plate_03_PMID31649305_Fig6i_Con_vs_IgG.jpg"),
        ],
        "short_desc": "Fig. 6i (p.9) day 1 `Con` (第 1 列) 与 `IgG` (第 4 列) 两组 3D 纤维蛋白凝胶肿瘤克隆明场显微图，经 ~1.08× 缩放与平移配准后呈现完全相同的细胞团边界、周围微粒与纤维纹理（NCC = 0.9858, inliers = 66）。",
        "verify_steps": [
            "1. 打开 `原文_31649305_main.pdf` 第 9 页 Fig. 6i，独立裁切 `day 1 Con` 与 `day 1 IgG` 两张子图。",
            "2. 执行仿射配准（缩放 ~1.08× + 平移）并计算归一化互相关 (NCC)，同时结合 `证据图_plate_03_PMID31649305_Fig6i_Con_vs_IgG.jpg` 目视核对细胞团与背景颗粒一一对应。",
        ],
    },
    {
        "num": "16",
        "folder": "16_2019_NatCommun_PMID31844113",
        "hit_uid": "BH-DIR-16",
        "year": 2019,
        "publisher": "Springer Nature",
        "journal": "Nature Communications",
        "pmid": "31844113",
        "pmcid": "PMC6915745",
        "doi": "10.1038/s41467-019-13700-6",
        "role": "Middle Co-Author (18/20; Last = Zhuo-Wei Hu)",
        "first_author_creator": "Zhuo-Wei Hu Lab (CAMS IMM)",
        "modality": "Source Data Excel",
        "notice_status": "未撤稿 / 零勘误（公平归因：通讯主导为胡卓伟团队）",
        "nature_pdf_slug": "s41467-019-13700-6",
        "springer_moesm": ["41467_2019_13700_MOESM3_ESM.xlsx"],
        "pmc_xml_id": "PMC6915745",
        "short_desc": "MOESM3 (<f>=0) 跨 5 张工作表检出 119 组硬编码精确 [M-δ, M, M+δ] 对称三复孔（Fig.2 Data: 18, Fig.3 Data: 17, Fig.5 Data: 20, Fig.8 Data: 16, Fig.S2 Data: 9），另伴 Fig. S3b 100× 小数位错打 (`3.6343E-2 / 3.1958E-2` 嵌于 `[3.3343±0.3000]` 对称结构中)。注：责任主导为通讯作者 Zhuo-Wei Hu (医科院药物所)，黄波为第 18/20 中间合作者。",
        "verify_steps": [
            "1. 检查 `数据_41467_2019_13700_MOESM3_ESM.xlsx` 的 `<f>` 公式数为 `0`。",
            "2. 扫描 `Fig.2 Data, Fig.3 Data, Fig.5 Data, Fig.8 Data, Fig.S2 Data` 验证 119 组精确对称中点，并核查 `Fig.S3b` 的 `3.3343±0.3000` 异常。",
            "3. 核验原文作者表，确认公平归因（Zhuo-Wei Hu 末位通讯，Bo Huang 为 18/20 中间作者）。",
        ],
    },
    {
        "num": "17",
        "folder": "17_2019_Immunity_2019_06_014",
        "hit_uid": "BH-DIR-17",
        "year": 2019,
        "publisher": "Cell Press (Elsevier)",
        "journal": "Immunity",
        "pmid": "31315035",
        "pmcid": "",
        "doi": "10.1016/j.immuni.2019.06.014",
        "role": "2nd-Last Co-Author (Last = Zhuo-Wei Hu)",
        "first_author_creator": "Zhuo-Wei Hu Lab (CAMS IMM)",
        "modality": "Primer BLAST",
        "notice_status": "2025年6月勘误未修复此引物错误（公平归因：胡卓伟末位通讯）",
        "local_files": [
            (r"data\bohuang_campus_downloads\wave1_browser\mmc1_2.pdf", "数据_Immunity2019_SI_mmc1_2.pdf"),
        ],
        "short_desc": "声称人类促纤维化关键因子 `TGFB1` 的 RT-qPCR 引物对，经 RefSeq BLAST 证实 100% (0-mm) 扩增其生物学功能相反的抗纤维化配体 `Homo sapiens BMP7`（160 bp）；2025年6月勘误未更正此表。注：Zhuo-Wei Hu 为末位通讯，黄波为倒数第二作者。",
        "verify_steps": [
            "1. 打开 `数据_Immunity2019_SI_mmc1_2.pdf`（补充材料引物表），提取宣称 `Human TGFB1` 的正反向引物序列。",
            "2. 运行 NCBI Primer-BLAST（人类 RefSeq RNA），验证其 0-mm 精确扩增 `Homo sapiens BMP7`（160 bp），对 `TGFB1` 无扩增。",
        ],
    },
    {
        "num": "18",
        "folder": "18_2018_CancerRes_CAN173719",
        "hit_uid": "BH-DIR-18",
        "year": 2018,
        "publisher": "AACR",
        "journal": "Cancer Research",
        "pmid": "29735547",
        "pmcid": "",
        "doi": "10.1158/0008-5472.can-17-3719",
        "role": "Last / Corresponding",
        "first_author_creator": "Bo Huang Lab (CAMS IBMS)",
        "modality": "Primer BLAST",
        "notice_status": "未撤稿 / 零勘误",
        "r1_scp": [
            ("/home/auditor/audit_BH11_aacr_2005_2021/papers/0008-5472.can-17-3719.pdf", "原文_CancerRes2018_CAN-17-3719.pdf"),
            ("/home/auditor/audit_BH10_wave2_sd_mendeley_aacr/raw/figshare_6510669_can173719_supp.pdf", "数据_figshare_6510669_can173719_supp.pdf"),
        ],
        "short_desc": "补充引物表中 `Itgb3` 正反向引物序列逐碱基完全相同 (`F == R`，物理上绝对无法 PCR 扩增)；同时伴 `GAPDH → GAPDHS` 错靶 (L2)。",
        "verify_steps": [
            "1. 打开 `数据_figshare_6510669_can173719_supp.pdf` 的 RT-qPCR 引物表，核验 `Itgb3` 正向与反向引物字符串完全相同（`F == R`）。",
            "2. 同时对同表 `GAPDH` 引物运行 BLASTN，核验其指向 `GAPDHS`。",
        ],
    },
    {
        "num": "19",
        "folder": "19_2016_CancerCell_2016_06_021",
        "hit_uid": "BH-DIR-19",
        "year": 2016,
        "publisher": "Cell Press (Elsevier)",
        "journal": "Cancer Cell",
        "pmid": "27505671",
        "pmcid": "",
        "doi": "10.1016/j.ccell.2016.06.021",
        "role": "Co-Senior / Middle (w/ Xuetao Cao)",
        "first_author_creator": "Yanfang Liu (刘艳芳)",
        "modality": "Primer BLAST",
        "notice_status": "未撤稿 / 零勘误",
        "local_files": [
            (r"data\bohuang_campus_downloads\wave2_browser\mmc2_1.pdf", "原文_CancerCell2016_mmc2_1.pdf"),
            (r"data\bohuang_campus_downloads\wave2_browser\mmc1_5.pdf", "数据_CancerCell2016_SI_mmc1_5.pdf"),
        ],
        "short_desc": "声称小鼠 `Cxcl1` 的 RT-qPCR 引物经 RefSeq BLAST 证实 0-mm 精确扩增另一完全不同的小鼠趋化因子基因 `Cxcl15`（183 bp），对 `Cxcl1` 无扩增。",
        "verify_steps": [
            "1. 打开 `原文_CancerCell2016_mmc2_1.pdf` 与 `数据_CancerCell2016_SI_mmc1_5.pdf`，定位宣称小鼠 `Cxcl1` 的正反向引物序列。",
            "2. 运行小鼠 RefSeq RNA NCBI Primer-BLAST，验证其 0-mm 扩增 `Mus musculus Cxcl15`（183 bp）而非 `Cxcl1`。",
        ],
    },
    {
        "num": "20",
        "folder": "20_2013_NatCommun_PMID24149070",
        "hit_uid": "BH-DIR-20",
        "year": 2013,
        "publisher": "Springer Nature",
        "journal": "Nature Communications",
        "pmid": "24149070",
        "pmcid": "",
        "doi": "10.1038/ncomms3508",
        "role": "Last / Corresponding",
        "first_author_creator": "Bo Huang Lab (HUST Tongji / CAMS)",
        "modality": "Image Forensics (300-DPI Verified)",
        "notice_status": "未撤稿 / 零勘误（重大新发现）",
        "local_files": [
            (r"data\bohuang_campus_downloads\24149070_10.1038_ncomms3508\24149070_main.pdf", "原文_24149070_main.pdf"),
            (r"reports\special_BH_gpu_image_nonoa\evidence\plate_01_PMID24149070_4way_IHC.jpg", "证据图_plate_01_PMID24149070_4way_IHC.jpg"),
        ],
        "short_desc": "跨 3 种不同抗体的 4 方免疫组化 (IHC) 切片平移复用团伙：`Fig. 1c PEPCK (Fasting -)`、`Fig. 1c PEPCK (Fasting +)`、`Fig. 1c G6Pase (Fasting -)` 与 `Fig. 2c 11β-HSD1 (Hepatoma)` 实为同一张肝癌组织视野经不同平移裁切复用（5 对两两配准 `inliers=114..382, NCC=0.752..0.839`）。",
        "verify_steps": [
            "1. 打开 `原文_24149070_main.pdf` 第 2 页（Fig. 1c）与第 3 页（Fig. 2c），独立裁切上述 4 张 IHC 子图。",
            "2. 对 4 张子图两两运行 SIFT/ORB + RANSAC 平移配准并计算重叠区 NCC，结合 `证据图_plate_01_PMID24149070_4way_IHC.jpg` 目视核对完全一致的细胞核团、空泡与染色边缘。",
        ],
    },
    {
        "num": "21",
        "folder": "21_2012_NatCommun_PMID23250412_EOC",
        "hit_uid": "BH-DIR-21",
        "year": 2012,
        "publisher": "Springer Nature",
        "journal": "Nature Communications",
        "pmid": "23250412",
        "pmcid": "",
        "doi": "10.1038/ncomms2282",
        "role": "Last / Corresponding",
        "first_author_creator": "Bo Huang Lab (HUST Tongji)",
        "modality": "Image Forensics (300-DPI Verified)",
        "notice_status": "期刊已于 2025-08-15 发布编辑部关注声明 (EOC: 10.1038/s41467-025-62941-1)",
        "local_files": [
            (r"data\bohuang_campus_downloads\23250412_10.1038_ncomms2282\23250412_main.pdf", "原文_23250412_main.pdf"),
            (r"reports\special_BH_gpu_image_nonoa\evidence\plate_02_PMID23250412_Fig1e_vs_Fig5a.jpg", "证据图_plate_02_PMID23250412_Fig1e_vs_Fig5a.jpg"),
        ],
        "short_desc": "Fig. 1e Control (p.3, H22 细胞 72 h 实验) 与 Fig. 5a Control (p.6, H22 细胞 48 h 微颗粒实验) 呈现同一明场视野平移重叠（`inliers=127, NCC=0.8392`）；该文已于 2025年8月被期刊发布编辑部关注声明 (EOC)。",
        "verify_steps": [
            "1. 打开 `原文_23250412_main.pdf` 第 3 页 Fig. 1e Control 与第 6 页 Fig. 5a Control，独立裁切并做平移配准与 NCC 核验。",
            "2. 核对 `证据图_plate_02_PMID23250412_Fig1e_vs_Fig5a.jpg` 中红框标注的平移重叠细胞群。",
        ],
    },
]

# Copy Master HTML & CSVs to root
shutil.copy2(
    os.path.join(REP_ROOT, "bohuang_complete_25yr_forensic_dossier", "bohuang_complete_dossier.html"),
    os.path.join(OUT_ROOT, "00_综合法证报告.html"),
)
shutil.copy2(
    os.path.join(REP_ROOT, "bohuang_complete_25yr_forensic_dossier", "bohuang_lineage_3gen_summary.csv"),
    os.path.join(OUT_ROOT, "00_三代师承干净分母对照表.csv"),
)

details_map = load_detailed_evidence()
manifest_rows = []

for p in PAPERS_21:
    pdir = os.path.join(OUT_ROOT, p["folder"])
    os.makedirs(pdir, exist_ok=True)
    collected = []
    missing = []

    # 1. Local files
    for rel_src, dst_name in p.get("local_files", []):
        ok, msg = copy_local(os.path.join(ROOT, rel_src), os.path.join(pdir, dst_name))
        (collected if ok else missing).append((dst_name, msg))
    for rel_src, dst_name in p.get("local_proofs", []):
        ok, msg = copy_local(os.path.join(ROOT, rel_src), os.path.join(pdir, dst_name))
        (collected if ok else missing).append((dst_name, msg))

    # 2. Springer Nature main article PDF via campus IP
    slug = p.get("nature_pdf_slug")
    if slug:
        pdf_name = f"原文_{slug}.pdf"
        ok, msg = http_download(
            f"https://www.nature.com/articles/{slug}.pdf",
            os.path.join(pdir, pdf_name),
            min_bytes=20000,
            expect_pdf=True,
        )
        if not ok and p.get("pmc_xml_id"):
            # Fallback to PMC XML if PDF blocked
            xml_name = f"原文_{p['pmc_xml_id']}_全文XML.xml"
            ok_x, msg_x = http_download(
                f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={p['pmc_xml_id']}&retmode=xml",
                os.path.join(pdir, xml_name),
                min_bytes=5000,
            )
            (collected if ok_x else missing).append((xml_name, f"pdf_fail({msg}) -> {msg_x}"))
        else:
            (collected if ok else missing).append((pdf_name, msg))

    # 3. Springer Nature MOESM Excel files via campus HTTP (with R2 scp fallback!)
    r2_map = {dst: rem for rem, dst in p.get("r2_fallback", [])}
    for moesm in p.get("springer_moesm", []):
        dst_name = f"数据_{moesm}"
        url = springer_esm_url(p["doi"], moesm)
        ok, msg = http_download(url, os.path.join(pdir, dst_name), min_bytes=3000, expect_xlsx=True)
        if not ok and dst_name in r2_map:
            ok, msg = scp_download(0, r2_map[dst_name], os.path.join(pdir, dst_name), min_bytes=3000)
        (collected if ok else missing).append((dst_name, msg))

    # 4. R1 SCP files (AACR PDFs/supp, Immunity 2025 Full+SI, Protein & Cell 2026 SI + XML)
    for rem_path, dst_name in p.get("r1_scp", []):
        ok, msg = scp_download(0, rem_path, os.path.join(pdir, dst_name), min_bytes=3000)
        (collected if ok else missing).append((dst_name, msg))

    # 5. Extra PMC XML for OUP Protein & Cell 2026 / OA Nature papers if no PDF yet
    if p["doi"] == "10.1093/procel/pwaf100":
        ok_p, msg_p = http_download(
            "https://pmc.ncbi.nlm.nih.gov/articles/PMC13161473/pdf/",
            os.path.join(pdir, "原文_pwaf100_PMC13161473.pdf"),
            min_bytes=20000,
            expect_pdf=True,
        )
        if ok_p:
            collected.append(("原文_pwaf100_PMC13161473.pdf", msg_p))

    # 6. Collect verbatim extra forensic records for this paper
    raw_extra = []
    if p["pmid"] in details_map:
        raw_extra.append(details_map[p["pmid"]])
    if p["doi"].lower() in details_map:
        raw_extra.append(details_map[p["doi"].lower()])
    if f"bh10::{p['doi'].lower()}" in details_map:
        raw_extra.append(details_map[f"bh10::{p['doi'].lower()}"])

    # 7. Write per-paper 造假描述与独立复核指南.md
    desc_lines = [
        f"# [{p['num']}] {p['journal']} ({p['year']}) — 独立 AI 复核说明书",
        "",
        "## 一、论文基本信息",
        f"- **内部编号**：`{p['hit_uid']}`",
        f"- **期刊 / 出版商**：*{p['journal']}*（{p['publisher']}），**{p['year']} 年**",
        f"- **DOI**：`{p['doi']}` ｜ **PMID**：`{p['pmid'] or 'N/A'}` ｜ **PMCID**：`{p['pmcid'] or 'N/A'}`",
        f"- **黄波署名角色**：{p['role']}",
        f"- **第一作者 / 文档创建者**：{p['first_author_creator']}",
        f"- **违规模态**：`{p['modality']}`",
        f"- **当前期刊声明状态**：{p['notice_status']}",
        "",
        "## 二、本文件夹已打包文件清单",
    ]
    for fn, st in collected:
        desc_lines.append(f"- ✅ `{fn}`（{st}）")
    for fn, st in missing:
        desc_lines.append(f"- ⚠️ `{fn}`（未能自动抓取：{st}，请通过 DOI `https://doi.org/{p['doi']}` 补充核验）")

    desc_lines += [
        "",
        "## 三、核心造假 / 数据异常事实摘要",
        p["short_desc"],
        "",
        "## 四、给独立复核 AI 的零盲区验证步骤（请独立编程/比对，不要盲信本摘要）",
    ]
    desc_lines.extend(p["verify_steps"])
    desc_lines += [
        "",
        "### 独立复核输出要求",
        "请独立 AI 仅基于本文件夹内的原始文件运行验证后，输出：",
        "1. 裁定结论：`CONFIRMED_L1`（确凿实锤）/ `DOWNGRADE_L2`（降级中度缺陷）/ `DISPUTED_FP`（发现良性解释，推翻）；",
        "2. 你自己独立复算的精确数值、单元格坐标、BLAST 比对结果或像素配准 NCC；",
        "3. 是否存在本说明遗漏的任何良性假阳性可能（如公式、归一化、标准曲线、共用对照、别名基因等）。",
    ]

    if raw_extra:
        desc_lines += [
            "",
            "## 五、原始审计波次逐条机器记录（供精确核对序列/坐标）",
            "```json",
            json.dumps(raw_extra, ensure_ascii=False, indent=2)[:8000],
            "```",
        ]

    with open(os.path.join(pdir, "造假描述与独立复核指南.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(desc_lines) + "\n")

    has_pdf = any(fn.startswith("原文") for fn, _ in collected)
    has_data = any(fn.startswith(("数据_", "证据图_", "原文与数据_")) for fn, _ in collected)
    manifest_rows.append({
        "序号": p["num"],
        "子文件夹": p["folder"],
        "编号": p["hit_uid"],
        "年份": p["year"],
        "出版商": p["publisher"],
        "期刊": p["journal"],
        "DOI": p["doi"],
        "PMID": p["pmid"],
        "黄波角色": p["role"],
        "模态": p["modality"],
        "期刊状态": p["notice_status"],
        "含原文": "YES" if has_pdf else "PARTIAL_SEE_README",
        "含原始数据或图证": "YES" if has_data else "NO",
        "已打包文件列表": "; ".join(fn for fn, _ in collected),
        "核心摘要": p["short_desc"],
    })
    print(f"[{p['num']}/21] {p['folder']}: OK={len(collected)} MISS={len(missing)}")

# Also add 99_附_独立师承与L2参考（非黄波直接L1）
extra_dir = os.path.join(OUT_ROOT, "99_附_独立师承与L2参考（非黄波直接L1）")
os.makedirs(extra_dir, exist_ok=True)
for rel_src, dst_name in [
    (r"reports\special_BH4_image_blast_vector\evidence\L1_PMC5190026_Fig1A_vs_Fig7D_rot270.jpg", "师承Gen1_冯作化_2016_Oncotarget_rot270.jpg"),
    (r"reports\special_BH4_image_blast_vector\evidence\L1_PMC4452156_Fig1a_Control_vs_THH_rot180.jpg", "师承Gen1_冯作化_2015_CancerSci_rot180.jpg"),
    (r"reports\bohuang_complete_25yr_forensic_dossier\bohuang_master_verified_hits_dedup.csv", "全28篇四分法隔离总表.csv"),
    (r"reports\bohuang_complete_25yr_forensic_dossier\bohuang_complete_dossier.md", "25年总卷宗白皮书.md"),
]:
    copy_local(os.path.join(ROOT, rel_src), os.path.join(extra_dir, dst_name))

# Write 00_黄波21篇L1汇总总表.csv
csv_idx = os.path.join(OUT_ROOT, "00_黄波21篇L1汇总总表.csv")
with open(csv_idx, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(manifest_rows[0].keys()))
    w.writeheader()
    w.writerows(manifest_rows)

# Write 00_总说明_独立AI复核指南.md
readme_lines = [
    "# 黄波（Bo Huang）全部 21 篇未撤稿旗舰 L1 造假证据总包 — 独立 AI 复核指南",
    "",
    f"> **打包时间**：{datetime.now().strftime('%Y-%m-%d %H:%M:%S +08:00')} ｜ **涵盖范围**：黄波直接署名未撤稿 L1 论文全部 **21 篇**（横跨 Springer Nature / Cell Press / AACR / AAAS Science / JCI / OUP 6 大出版商）｜ **独立隔离**：无黄波署名的师承/合作者论文及 L2 论文已严格放于 `99_附_独立师承与L2参考（非黄波直接L1）/`，绝不混入 21 篇主清单。",
    "",
    "## 一、如何让另一个独立 AI 进行盲态对抗复核（推荐直接复制下方提示词）",
    "",
    "```text",
    "你是一名独立的第三方科研数据完整性法证审查员。请逐一打开本文件夹下 01_ 至 21_ 共 21 个子目录。",
    "每个子目录均包含：原始论文 PDF/XML、原始 Source Data Excel / 补充材料 PDF / 视觉图版，以及《造假描述与独立复核指南.md》。",
    "请不要盲信说明书结论，而是严格执行以下独立对抗验证：",
    "1. 对所有 Excel 类案件：亲自用 Python 读取原始 .xlsx 压缩包中的 xl/worksheets/*.xml 与 docProps/core.xml，独立核验 <f> 公式标签数、逐行重算等差步长/平移差值/恒定比值/对称中点/键盘小数概率 p 值，并主动尝试寻找良性解释（标准曲线、归一化、共享对照、仪器量化等）；",
    "2. 对所有引物/siRNA 类案件：亲自从原始补充材料 PDF/Excel 中抄录碱基序列，独立比对人/鼠 RefSeq RNA 及全部官方基因别名；",
    "3. 对所有图像类案件：亲自从原始论文 PDF 高分辨率渲染并裁切对应子图，独立做特征点配准、缩放/平移叠加与视觉核查；",
    "4. 最终输出一份逐篇复核表（01–21），对每篇给出【CONFIRMED_L1 / DOWNGRADE_L2 / DISPUTED_FP】裁定及你自己的独立复算证据。",
    "```",
    "",
    "## 二、21 篇主证据子目录打包完整度一览",
    "",
    "| 序号 | 子文件夹 | 年份 | 期刊 | DOI | 模态 | 原文 | 原始数据/图证 |",
    "|---|---|---:|---|---|---|---|---|",
]
for r in manifest_rows:
    readme_lines.append(
        f"| {r['序号']} | `{r['子文件夹']}/` | {r['年份']} | *{r['期刊']}* | `{r['DOI']}` | {r['模态']} | {r['含原文']} | {r['含原始数据或图证']} |"
    )

with open(os.path.join(OUT_ROOT, "00_总说明_独立AI复核指南.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(readme_lines) + "\n")

total_bytes = sum(
    os.path.getsize(os.path.join(dp, fn))
    for dp, _, fns in os.walk(OUT_ROOT)
    for fn in fns
)
print(f"\nDONE! Total package size: {total_bytes / (1024*1024):.2f} MB across {len(manifest_rows)} folders.")
