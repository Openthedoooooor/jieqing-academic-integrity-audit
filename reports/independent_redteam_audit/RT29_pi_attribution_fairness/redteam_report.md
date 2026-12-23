# RT-29 Independent Red Team Report: Named PI Serial-Lab Attribution, Chinese Homonym Collision & Middle-Author Fairness Audit

- **Audit Date**: `2026-12-21`
- **Compute & Primary Verification**: Executed on **R1** (`~/rt_work/rt29/`, 6 threads) against live **NCBI PubMed XML** (`295/295` hits) and **OpenAlex API** (`302/302` hits).
- **Files Audited**:
  - [top100_p0_serial_labs.csv](file:///d:/coding/论文审查/ledger/macro_analysis/top100_p0_serial_labs.csv)
  - [build_p0_campus_shortlist.py](file:///d:/coding/论文审查/src/collector/build_p0_campus_shortlist.py)
  - [live_unique_l1_papers_master.csv](file:///d:/coding/论文审查/ledger/macro_analysis/live_unique_l1_papers_master.csv)
  - [live_cluster_comparison_matrix.csv](file:///d:/coding/论文审查/ledger/macro_analysis/live_cluster_comparison_matrix.csv)
  - [scientific_integrity_grand_trends_report_v3.html](file:///d:/coding/论文审查/reports/grand_synthesis/scientific_integrity_grand_trends_report_v3.html)

---

## Executive Verdict: **HIGH SEVERITY — Iron Law #2 Violated Across Both Pipelines**

While `live_unique_l1_papers_master.csv` stores raw `pi_or_corresponding` strings without a canonical **ORCID / OpenAlex ID**, naive PI-name aggregation produces **18 confirmed multi-scientist Chinese homonym collisions**, **15 PIs with non-corresponding middle-author attributions**, and **5 Non-Mainland corresponding-author leaks**. Meanwhile, `top100_p0_serial_labs.csv` is **NOT** a confirmed L1 list (`0/100` overlap with `live_unique_l1_papers_master.csv`) and is corrupted by a **bare-substring scoring bug** (`"lin"`, `"jiang"`), producing absurd homonym misattributions (e.g., crediting a USTC/PUMCH *ACS Nano* bismuthene cancer paper to rice biologists Jiayang Li / Hong Yu).

---

## 1. 18 Confirmed TRUE Homonym Collisions in `live_unique_l1_papers_master.csv`

Verified via **ORCID + OpenAlex Author ID + institutional email + department**:

| Name | Rows | Distinct Scientists | Collision Breakdown (Exact Institutions & ORCIDs) |
|---|---:|---:|---|
| **Lei Zhang** | 4 | **4** | Nantong Univ (`chmed.2026.05.011`) vs **SDFMU Orthopedics** (`0000-0002-9061-289X`) vs **Chinese Academy of Forestry — Tree Genetics** (`leizhang1142@caf.ac.cn`) vs **Shanghai Univ Med** (`0000-0002-2494-5696`) |
| **Jing Zhang** | 3 | **3** | SYSU 3rd Hosp (`0000-0003-0375-7095`) vs **NJUPT Flexible Electronics** (`0000-0003-3666-1460`) vs **WHU Zhongnan Hosp** (`0000-0001-6438-9113`) |
| **Yan Zhang** | 3 | **3** | PKU Cardiology (`0000-0002-8322-467X`) vs **Guangdong Women & Children Hosp Radiology** (`0000-0003-0159-9062`) vs **ZJU Sir Run Run Shaw Hosp** (`0000-0003-2189-0244`) |
| **Li Zhang** | 3 | **3** | SJTU Xinhua Hosp (`0000-0002-6906-3275`) vs **JNU Brain Science** (`0000-0003-1489-0879`) vs **US NIH/NIAAA Bethesda** (`lzhang@mail.nih.gov`, `NON_MAINLAND_LEAK`!) |
| **Wei Zhang** | 3 | **3** | PKU Ecology (`advs.202518072`) vs **Tsinghua IDG/McGovern** (`0000-0002-1648-3364`) vs **GD Pharm Univ 1st Hosp** (`0000-0002-4832-6961`, pos 21/23 middle) |
| **Yong Xu** | 7 | **3** | NMU Cardiovascular (`yjxu@njmu.edu.cn`, 5 papers) vs **NMU Eye Hosp** (`yxu4696@njmu.edu.cn`) vs **NMU Jiangning Hosp** (pos 3/9 middle; AI rawPI noted `NOT 81725001`) |
| **Wei Zhao** | 5 | **3** | SDU Pathogenic Biol (`wzhao@sdu.edu.cn`, 3 papers) vs **SDU Qilu Clinical Trials** (`zhao4wei2@hotmail.com`) vs **XJTU Stomatology** (pos 2/14 middle) |
| **Wei Li** | 6 | **2 (+1)** | CAS-IOZ/GWCMC (`leways@ioz.ac.cn`, 4 papers) vs **SDU Provincial Hosp** (`0009-0001-5051-7791`, `sciadv.adg3365`); `s41467-021-23201-0` is `Chun-Wei Li` (substring match!) |
| **Chao Liu** | 4 | **2** | CAS-IOZ/GWCMC (`0000-0002-8844-0697`, 3 papers) vs **XMU Public Health** (`liuchao66888@xmu.edu.cn`, `0000-0003-1951-2375`) |
| **Yong Liu** | 7 | **2** | WHU Life Sciences (`liuyong31279@whu.edu.cn`, 6 papers) vs **Nankai Univ** (`y.liu@nankai.edu.cn`, `0000-0003-1738-7857`) |
| **Wen Liu** | 8 | **2** | XMU Pharm Sci (`w2liu@xmu.edu.cn`, 7 papers) vs **Qilu Hosp Qingdao Stomatology** (`0000-0002-7364-0469`) |
| **Xiao Yu** | 6 | **2** | SDU Physiology (`yuxiao@sdu.edu.cn`, 4 papers) vs **GDPH/SMU Clinical Lab Med** (`0000-0003-2491-9110`, 2 papers) |
| **Bin Li** | 4 | **2** | Soochow Univ Orthopedics (`binli@suda.edu.cn`, 3 papers) vs **SJTU Ruijin Hosp** (`0000-0002-7640-8884`) |
| **Sheng Wang** | 5 | **2 (+2)** | USTC 1st Hosp (`iamsheng2020@ustc.edu.cn`, 2 papers) vs **CAS-CEMCS** (`wangsheng@sibcb.ac.cn`); 2 more are `Lian-Sheng Wang` / `Guang-Sheng Wang` |
| **Tao Wang** | 3 | **2** | WHUT Materials (`twang@whut.edu.cn`, 2 papers) vs **SYSU 7th Hosp Shenzhen** (`wangtao@sysush.com`) |
| **Ji Li** | 4 | **2** | CSU Xiangya Dermatology (`liji_xy@csu.edu.cn`, 3 papers) vs **Southwest Med Univ Cardiology** (`0009-0008-4484-4041`) |
| **Yang Hou** | 3 | **2** | ZJU Chem Eng (`yhou@zju.edu.cn`, 2 papers) vs **CMU Shengjing Hosp Radiology** (`qims-24-15`) |
| **Yan Liu** | 5 | **2** | NMU Stem Cell (`0000-0003-2918-5398`, 4 papers; 1 `NONCN` middle) vs **XJTU Endocrinology** (`s41418-026-01927-y`, pos 2/11 middle) |

### False Homonym Alarms Explicitly Acquitted (Same Scientist, Verified)
To enforce 0% false positives, we **acquit** the homonym flag for: **Bo Huang** (`tjhuangbo@hotmail.com`, 11/11), **Zi-Jiang Chen** (`chenzijiang@hotmail.com`, 2/2), **Xinyang Hu** (`hxy0507@zju.edu.cn`, 3/3), **Guozhi Xiao** (`xiaogz@sustech.edu.cn`, 3/3), **Zhi Zhang** (`zhizhang@ustc.edu.cn`, 4/4), **Zhiqiang Liu** (`0000-0002-0677-8097`, moved TMU → SDFMU), **Hui Xie** (`huixie@csu.edu.cn`, 3/3), **Tao Cheng** (PUMCH/CAMS, 3/3), **Lei Zheng** (Nanfang Hospital SMU, 4/4), and **Aifu Lin** (`linaifu@zju.edu.cn`, 2/2).

---

## 2. Middle-Author Guilt-by-Association & Non-Mainland Leaks (`live_unique_l1_papers_master.csv`)

### Notable Middle-Author Non-Corresponding Attributions
- **Dali Li** (ECNU): **3/3 (100%)** are middle non-corresponding (`19/28`, `9/23`, `10/14`).
- **Tao Cheng** (PUMCH/CAMS): **2/3 (67%)** are middle non-corresponding (`18/21`, `14/21`; `s41467-020-17525-6` is also `NON_MAINLAND_LEAK`).
- **Jun Cui** (SYSU): **2/8** are middle non-corresponding (`30/33`, `15/23`).
- **Xiaoping Miao** (WHU): **2/7** are middle non-corresponding (`7/9`, `14/18`).
- **Yong Liu** (WHU): **2/7** are middle non-corresponding (`11/13`, `29/35`).
- **Bo Huang** (CAMS/HUST): **1/11** is middle non-corresponding (`18/20` on `s41467-019-13700-6`).
- **Peng Jiang** (Tsinghua): **1/7** is middle non-corresponding (`16/18` on `s41467-020-15819-3`, *properly annotated as co-author*).
- **Wen Liu** (XMU): **1/8** is middle non-corresponding (`13/19` on `pnas.2607452123`, *properly annotated*).
- **Bo Zhong** (WHU): **1/6** (`20/24`), **Xinyang Hu** (ZJU): **1/3** (`18/22`), **Chaojun Li** (NMU): **1/3** (`15/21`).

### 5 Non-Mainland Leaks (FP-10) Caught in Master L1 Sample
1. `10.1038/s42255-021-00357-z` (`Li Zhang`): US **NIH/NIAAA**, Bethesda, MD (`lzhang@mail.nih.gov`).
2. `10.1038/s41467-023-38443-3` (`Jing Liu`, 1st author): **Harvard Medical School / BIDMC**, Boston, MA; corr. Gordon J. Freeman.
3. `10.1038/s41586-022-05030-3` (`Yuguo Chen` co-author): Non-CN corresponding author (**Karolinska Institutet**, Sweden).
4. `10.1038/s41593-025-02117-8` (`Yan Liu`, middle `10/14`): Non-CN corresponding author.
5. `10.1038/s41467-020-17525-6` (`Tao Cheng`, middle `14/21`): Non-CN corresponding author.

---

## 3. `top100_p0_serial_labs.csv` & `live_cluster_comparison_matrix.csv` Failures

1. **`0/100` Overlap with Confirmed L1 Master**: `top100_p0_serial_labs.csv` (dated `2026-12-16`) is actually 100/100 from `need_institutional_pdf_master.csv` (paywalled PDF request queue), NOT confirmed L1 serial-lab hits.
2. **Broken Substring Scoring Bug**: `build_p0_campus_shortlist.py` lines 28–44 checks `if any(k in pi for k in SERIAL_KW)` with bare substrings `"lin"`, `"jiang"`, `"hong"`, awarding `+50` fake serial-lab points to unrelated names (`Linzhang Huang`, `Junling Liu`, `Hongcheng Lin`, `Qing Jiang`, `Hao Jiang`, `Jiang-Ning Zhou`, `Ling-Qiang Zhu`, `Rong-Lin Cai`).
3. **Egregious Homonym Misattribution (Rank #34)**: `10.1021/acsnano.0c06656` (*Few-Layer Bismuthene for Checkpoint Knockdown Enhanced Cancer Immunotherapy*, USTC/PUMCH/CAMS) is credited to **`Hub C66-C1: Jiayang Li / Hong Yu (李家洋/余泓)`** (famous CAS-IGDB rice biologists!). PubMed/OpenAlex confirm **Jiayang Li is a different person at pos `12/15` middle**, and **Hong Yu is not even an author on the paper**.
4. **18 Middle-Author Pairs & 11 Missing Authors**: e.g., `Jihui Hao` is middle author (`11/17`, `14/19`, `13/22`) on 3 *Mol Cell* papers; `Hong Yu` is missing from 7/16 papers attributed to `Jiayang Li / Hong Yu`.
5. **31/100 Already Carry Erratum/EOC Notices** (0 retracted).
6. **Corrupted Cluster Matrix**: **170/179 rows** in `live_cluster_comparison_matrix.csv` (`C9`–`C201`) show `seed_core_audited_n=0` with nonzero `seed_core_l1` (e.g., `C109: 180/0 = 0.0%`), making displayed rates invalid.

---

## 4. Required Remediation
1. **Enforce ORCID / OpenAlex Author ID** as the primary key in `live_unique_l1_papers_master.csv` before any PI-level aggregation; never group by bare romanized English name.
2. **Add `is_corresponding` and `author_position` columns** to separate senior/corresponding accountability from middle-author co-authorship.
3. **Quarantine the 5 `NON_MAINLAND_LEAK` rows** above from the Mainland China L1 table.
4. **Fix `build_p0_campus_shortlist.py`** to replace bare substring matching with exact ORCID/ID matching and rename `top100_p0_serial_labs.csv` to clarify it is a paywalled PDF queue, not confirmed L1 hits.
5. **Fix `live_cluster_comparison_matrix.csv`** denominator bugs for clusters `C9`–`C201`.
