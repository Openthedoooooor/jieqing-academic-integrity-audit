#!/usr/bin/env python3
"""Step 5b: Cell-by-cell openpyxl (values + formulas) + paper metadata forensic verification dump
for ALL top Part-2 Wave-3 JCI & PLOS Biology finalists."""

import json
import warnings
from pathlib import Path
import openpyxl

warnings.filterwarnings("ignore")

BASE = Path("/home/auditor/10T3/paper_audit/cluster_C41_jci_plosb_w3")
X2 = BASE / "xlsx_part2"

p2_man = json.loads((BASE / "metadata/part2_harvest_manifest.json").read_text(encoding="utf-8"))
META = {}
for jkey, d in p2_man.items():
    for r in d["papers"]:
        META[r["pmcid"]] = r

def phead(pmcid: str, out: list):
    m = META.get(pmcid, {})
    out.append(
        f"\n>>> {pmcid} (PMID={m.get('pmid','')}, {m.get('journal','')} {m.get('year','')}, DOI={m.get('doi','')})\n"
        f"    Title: {m.get('title','')}\n"
        f"    LastAuthors: {m.get('last_authors',[])} | Aff: {m.get('last_aff','')[:160]}\n"
        f"    Grants: {m.get('grants',[])}"
    )

def dump_block(path: Path, sheet_name: str, r1: int, r2: int, c1: int, c2: int, title: str, out: list):
    out.append(f"  -- {title} [{path.name} :: {sheet_name} R{r1}:{r2} C{c1}:{c2}] --")
    if not path.exists():
        out.append("    [FILE NOT FOUND]")
        return
    wb_v = openpyxl.load_workbook(path, data_only=True, read_only=True)
    wb_f = openpyxl.load_workbook(path, data_only=False, read_only=True)
    if sheet_name not in wb_v.sheetnames:
        out.append(f"    [SHEET NOT FOUND; avail={wb_v.sheetnames[:12]}]")
        wb_v.close(); wb_f.close()
        return
    ws_v = wb_v[sheet_name]
    ws_f = wb_f[sheet_name]
    v_rows = list(ws_v.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True))
    f_rows = list(ws_f.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2, values_only=True))
    for i, (vr, fr) in enumerate(zip(v_rows, f_rows), start=r1):
        cells_s = []
        for j, (v, f) in enumerate(zip(vr, fr), start=c1):
            if v is None and f is None:
                continue
            col_l = openpyxl.utils.get_column_letter(j)
            if isinstance(f, str) and f.startswith("="):
                cells_s.append(f"{col_l}={v!r}[F:{f}]")
            else:
                vs = f"{v:.7g}" if isinstance(v, float) else repr(v)
                cells_s.append(f"{col_l}={vs}")
        if cells_s:
            out.append(f"    R{i:03d}: " + " | ".join(cells_s[:16]))
    wb_v.close(); wb_f.close()

def main():
    out = []
    # ==================== WAVE-3 JCI FINALISTS ====================
    out.append("==================== PART 2A: WAVE-3 JCI FINALISTS ====================")

    # 1. PMC13626824: F2a_PERTURB_FORMULA sFIG6K + Fig4 K Men1 KO==Vector + Sfig2D-E 0.989796 scaling!
    phead("PMC13626824", out)
    f = X2 / "JCI/PMC13626824/jci-136-202709-s052.xlsx"
    dump_block(f, "sFIG6K", 1, 20, 1, 15, "sFIG6K formulas", out)
    dump_block(f, "Fig4 K", 1, 22, 1, 12, "Fig4 K Men1 KO vs Vector", out)
    dump_block(f, "Fig4 I", 1, 22, 1, 12, "Fig4 I", out)
    dump_block(f, "Sfig2D-E", 1, 12, 1, 10, "Sfig2D-E ratio 0.9898", out)

    # 2. PMC13367968: Figure 8 SEQ6 (p=4.74e-20) + integer-prefix edits on .2345/.4567/.6789/.9012 + Figure 10 exact dups!
    phead("PMC13367968", out)
    f = X2 / "JCI/PMC13367968/jci-136-198270-s184.xlsx"
    dump_block(f, "Figure 8", 1, 38, 1, 20, "Figure 8 R1:38 C1:20", out)
    dump_block(f, "Figure 10", 1, 12, 31, 55, "Figure 10 headers C31:55", out)

    # 3. PMC13178652: Fig. S7A Z3:AK8 == AR3:BC8!
    phead("PMC13178652", out)
    f = X2 / "JCI/PMC13178652/jci-136-199285-s312.xlsx"
    dump_block(f, "Fig. S7A", 1, 12, 25, 38, "Fig. S7A C25:38 (Y..AL)", out)
    dump_block(f, "Fig. S7A", 1, 12, 43, 56, "Fig. S7A C43:56 (AQ..BD)", out)

    # 4. PMC13318118: Fig3 Normal1 == Normal2 == Normal3 + Fig1 tenth-digit tail + SFig4 F6_SYM
    phead("PMC13318118", out)
    f = X2 / "JCI/PMC13318118/jci-136-200522-s205.xlsx"
    dump_block(f, "Fig3", 66, 84, 1, 10, "Fig3 R66:84 Normal1/2/3", out)
    dump_block(f, "Fig1", 1, 28, 7, 12, "Fig1 C7:12 tenth-digit", out)
    dump_block(f, "SFig4", 1, 16, 1, 10, "SFig4 F6_SYM", out)

    # 5. PMC13819685: 51 F6_SYM_TRIPLICATE_OFFSET in Figure 4G + Fig 1H/1K/2B/3C/3K
    phead("PMC13819685", out)
    f = X2 / "JCI/PMC13819685/jci-136-207142-s229.xlsx"
    dump_block(f, "Figure 4G", 1, 25, 1, 12, "Figure 4G R1:25", out)
    dump_block(f, "Figure 1H", 1, 10, 1, 6, "Figure 1H", out)
    dump_block(f, "Figure 1K", 1, 10, 1, 6, "Figure 1K", out)

    # 6. PMC13819694: ooxml_flags 90 formulas + Figure 6A WT-9 vs KI-5
    phead("PMC13819694", out)
    f = X2 / "JCI/PMC13819694/jci-136-202399-s121.xlsx"
    wb_tmp = openpyxl.load_workbook(f, data_only=False, read_only=True)
    out.append(f"  Sheets: {wb_tmp.sheetnames}")
    for sn in wb_tmp.sheetnames:
        ws = wb_tmp[sn]
        f_cnt = 0
        f_ex = []
        for r_idx, row in enumerate(ws.iter_rows(values_only=True), 1):
            for c_idx, val in enumerate(row, 1):
                if isinstance(val, str) and val.startswith("="):
                    f_cnt += 1
                    if len(f_ex) < 5:
                        f_ex.append(f"{openpyxl.utils.get_column_letter(c_idx)}{r_idx}:{val}")
        if f_cnt > 0:
            out.append(f"    Sheet {sn!r}: {f_cnt} formulas, samples={f_ex}")
    wb_tmp.close()
    dump_block(f, "Figure 6A", 1, 18, 8, 12, "Fig 6A C8:12", out)
    dump_block(f, "Figure 6A", 1, 18, 24, 28, "Fig 6A C24:28", out)

    # 7. PMC13221233: Fig 6H WT-D0 TPO- == TPO+ AND Fig 2H WT == MplW514L!
    phead("PMC13221233", out)
    f = X2 / "JCI/PMC13221233/jci-136-199690-s086.xlsx"
    dump_block(f, "Fig 6H", 1, 10, 1, 10, "Fig 6H TPO- vs TPO+", out)
    dump_block(f, "Fig 2H", 1, 20, 1, 12, "Fig 2H WT vs MplW514L", out)

    # 8. PMC13221234: SFigure 15C/15E Aspartate + Figure 1C/1D
    phead("PMC13221234", out)
    f = X2 / "JCI/PMC13221234/jci-136-199716-s025.xlsx"
    dump_block(f, "SFigure 15C", 1, 12, 1, 8, "SFig 15C", out)
    dump_block(f, "SFigure 15E", 1, 12, 1, 8, "SFig 15E", out)

    # 9. PMC13574146: SFig 8 BV16:CD17 + Z4:AG6 + SFig 13 (a+b=2.0)
    phead("PMC13574146", out)
    f = X2 / "JCI/PMC13574146/jci-136-202787-s094.xlsx"
    dump_block(f, "Supplemental Figure 8", 1, 10, 25, 36, "SFig 8 Z:AJ R1:10", out)
    dump_block(f, "Supplemental Figure 8", 13, 22, 73, 84, "SFig 8 BU:CF R13:22", out)
    dump_block(f, "Supplemental Figure 13", 1, 12, 1, 8, "SFig 13 R1:12", out)

    # 10. PMC13574151: Fig. S4K Col Q vs R (run=15/16!)
    phead("PMC13574151", out)
    f = X2 / "JCI/PMC13574151/jci-136-207089-s044.xlsx"
    dump_block(f, "Fig. S4K", 1, 22, 14, 22, "Fig. S4K C14:22", out)

    # 11. PMC13668642: SFig 5 Row 6 vs 7 (24/29!) + Fig 6
    phead("PMC13668642", out)
    f = X2 / "JCI/PMC13668642/jci-136-201573-s089.xlsx"
    dump_block(f, "supplementary Figure 5", 1, 12, 1, 16, "SFig 5 R1:12", out)
    dump_block(f, "Figure 6", 1, 14, 1, 16, "Fig 6 R1:14 C1:16", out)
    dump_block(f, "Figure 6", 1, 14, 19, 36, "Fig 6 R1:14 C19:36", out)
    dump_block(f, "Figure 6", 24, 36, 1, 14, "Fig 6 R24:36 C1:14", out)

    # 12. PMC13528938: Fig.1 X4:X7 == Fig.4 K5:K8 & W4:W7 == S2 AE4:AE7 & F6_SYM
    phead("PMC13528938", out)
    f = X2 / "JCI/PMC13528938/jci-136-206862-s009.xlsx"
    dump_block(f, "Fig.1", 1, 18, 20, 28, "Fig.1 T:AB R1:18", out)
    dump_block(f, "Fig.4", 1, 12, 9, 15, "Fig.4 I:O R1:12", out)
    dump_block(f, "S2", 1, 12, 28, 34, "S2 AB:AH R1:12", out)

    # 13. PMC13626821: Fig S8B D14:U14 == D15:U15 & S8E offset
    phead("PMC13626821", out)
    f = X2 / "JCI/PMC13626821/jci-136-201406-s023.xlsx"
    dump_block(f, "FigureS8B", 1, 20, 1, 16, "FigureS8B R1:20", out)
    dump_block(f, "FigureS8E", 1, 16, 1, 8, "FigureS8E R1:16", out)

    # 14. PMC13178654: 4G Row 2 vs 17, Row 8 vs 18, 1B vs 1D
    phead("PMC13178654", out)
    f = X2 / "JCI/PMC13178654/jci-136-196636-s281.xlsx"
    dump_block(f, "4G", 1, 22, 1, 14, "4G R1:22", out)
    dump_block(f, "1B", 1, 12, 1, 6, "1B", out)
    dump_block(f, "1D", 1, 12, 1, 6, "1D", out)

    # 15. PMC13132368, PMC13262724, PMC13722395, PMC13262727, PMC13132371
    phead("PMC13132368", out)
    f = X2 / "JCI/PMC13132368/jci-136-193848-s018.xlsx"
    dump_block(f, "Figure 1D", 1, 10, 1, 6, "Fig 1D", out)
    dump_block(f, "Figure 2D", 1, 10, 1, 6, "Fig 2D", out)
    dump_block(f, "Figure 9D", 1, 10, 1, 6, "Fig 9D", out)

    phead("PMC13262724", out)
    f = X2 / "JCI/PMC13262724/jci-136-200316-s187.xlsx"
    dump_block(f, "Fig. 3E", 1, 28, 1, 6, "Fig 3E", out)
    dump_block(f, "Fig. S3B", 1, 20, 1, 6, "Fig S3B", out)

    phead("PMC13722395", out)
    f = X2 / "JCI/PMC13722395/jci-136-207077-s214.xlsx"
    dump_block(f, "Supplemental Figure 13C", 1, 10, 20, 26, "SFig 13C", out)
    dump_block(f, "Supplemental Figure 13E", 1, 10, 14, 20, "SFig 13E", out)
    dump_block(f, "Supplemental Figure 13H", 1, 12, 4, 22, "SFig 13H", out)

    phead("PMC13262727", out)
    f = X2 / "JCI/PMC13262727/jci-136-196112-s298.xlsx"
    dump_block(f, "Supplemental figure 16", 1, 24, 6, 13, "SFig 16 int-tail", out)

    phead("PMC13132371", out)
    f = X2 / "JCI/PMC13132371/jci-136-199516-s208.xlsx"
    dump_block(f, "Patient info", 1, 5, 16, 22, "Patient info headers", out)
    dump_block(f, "Patient info", 12, 18, 16, 22, "Patient info R12:18", out)
    dump_block(f, "Patient info", 76, 83, 16, 22, "Patient info R76:83", out)

    # ==================== WAVE-3 PLOS BIOLOGY FINALISTS ====================
    out.append("\n==================== PART 2B: WAVE-3 PLOS BIOLOGY FINALISTS ====================")

    # 1. PMC12851441: Fig. 5B vs S3B Fig ALL 4 COLUMNS scaled by EXACT 0.480417! + Fig 3H F6_SYM
    phead("PMC12851441", out)
    f = X2 / "PLOS_Biology/PMC12851441/pbio.3003581.s009.xlsx"
    dump_block(f, "Fig. 5B", 1, 15, 1, 8, "Fig. 5B R1:15", out)
    dump_block(f, "Fig. 5B", 34, 52, 1, 8, "Fig. 5B R34:52", out)
    dump_block(f, " S3B Fig", 1, 15, 1, 8, "S3B Fig R1:15", out)
    dump_block(f, " S3B Fig", 34, 52, 1, 8, "S3B Fig R34:52", out)
    dump_block(f, "Fig. 3H", 1, 12, 1, 10, "Fig. 3H", out)

    # 2. PMC13541193: Fig 1 & S2 Fig exact +0.1 offset across 10 consecutive rows in 4 separate panels!!
    phead("PMC13541193", out)
    f = X2 / "PLOS_Biology/PMC13541193/pbio.3003975.s010.xlsx"
    dump_block(f, "Fig 1", 1, 28, 17, 26, "Fig 1 Q:Z R1:28", out)
    dump_block(f, "S2 Fig", 1, 42, 8, 18, "S2 Fig H:R R1:42", out)
    dump_block(f, "S3 Fig", 70, 92, 1, 6, "S3 Fig R70:92", out)

    # 3. PMC13649122: ooxml_flags on s027 (196 formulas) & s028 (154 formulas) + Fig 7C SEQ6 p=8.3e-73 + Fig 6C/S5A/S17A
    phead("PMC13649122", out)
    for fn in ["pbio.3004016.s027.xlsx", "pbio.3004016.s028.xlsx"]:
        fp = X2 / "PLOS_Biology/PMC13649122" / fn
        wb_tmp = openpyxl.load_workbook(fp, data_only=False, read_only=True)
        out.append(f"  File {fn} sheets={wb_tmp.sheetnames[:15]}")
        for sn in wb_tmp.sheetnames:
            ws = wb_tmp[sn]
            fc, fex = 0, []
            for ri, row in enumerate(ws.iter_rows(values_only=True), 1):
                for ci, val in enumerate(row, 1):
                    if isinstance(val, str) and val.startswith("="):
                        fc += 1
                        if len(fex) < 6:
                            fex.append(f"{openpyxl.utils.get_column_letter(ci)}{ri}:{val}")
            if fc > 0:
                out.append(f"    {sn!r}: {fc} formulas, ex={fex}")
        wb_tmp.close()
    dump_block(X2 / "PLOS_Biology/PMC13649122/pbio.3004016.s027.xlsx", "Fig 7C", 98, 116, 1, 14, "Fig 7C SEQ6 R98:116", out)
    dump_block(X2 / "PLOS_Biology/PMC13649122/pbio.3004016.s027.xlsx", "Fig 6C", 1, 16, 1, 10, "Fig 6C", out)
    dump_block(X2 / "PLOS_Biology/PMC13649122/pbio.3004016.s028.xlsx", "S5A Fig", 1, 26, 1, 10, "S5A Fig", out)

    # 4. PMC13075795: Fig. 2(A.B) 3ΔPDE AC30:AC49 == 4ΔPDE AD171:AD190!! + Fig.3A/3C
    phead("PMC13075795", out)
    f = X2 / "PLOS_Biology/PMC13075795/pbio.3003750.s014.xlsx"
    dump_block(f, "Fig. 2(A.B)", 1, 5, 25, 34, "Fig. 2(A.B) headers C25:34", out)
    dump_block(f, "Fig. 2(A.B)", 28, 52, 28, 32, "Fig. 2(A.B) AC30:AC49", out)
    dump_block(f, "Fig. 2(A.B)", 169, 193, 28, 32, "Fig. 2(A.B) AD171:AD190", out)
    dump_block(f, "Fig. 3A", 1, 6, 20, 28, "Fig. 3A headers", out)
    dump_block(f, "Fig. 3C", 1, 6, 25, 33, "Fig. 3C headers", out)

    # 5. PMC12978566: S3 Fig B88:B106 == C88:C106 == D88:D106 + Fig 6 Row 15 vs 50
    phead("PMC12978566", out)
    f = X2 / "PLOS_Biology/PMC12978566/pbio.3003700.s007.xlsx"
    dump_block(f, "S3 Fig", 82, 108, 1, 8, "S3 Fig R82:108", out)
    dump_block(f, "Fig 6", 12, 20, 1, 12, "Fig 6 R12:20", out)
    dump_block(f, "Fig 6", 47, 55, 1, 12, "Fig 6 R47:55", out)

    # 6. PMC13178990: Figure 3 H80:H88 vs I94:I102 (0.8605x), H94:H101 vs N94:N101 (0.9697x), B18:C26 == B94:C102!
    phead("PMC13178990", out)
    f = X2 / "PLOS_Biology/PMC13178990/pbio.3003796.s005.xlsx"
    dump_block(f, "Figure 3", 14, 38, 1, 6, "Fig 3 R14:38 C1:6", out)
    dump_block(f, "Figure 3", 76, 105, 1, 16, "Fig 3 R76:105 C1:16", out)

    # 7. PMC13089896: Fig 1A F4a_JITTER + S1G Fig F4c_CONST_OFFSET
    phead("PMC13089896", out)
    dump_block(X2 / "PLOS_Biology/PMC13089896/pbio.3003381.s015.xlsx", "Fig 1A", 1, 22, 1, 16, "Fig 1A", out)
    dump_block(X2 / "PLOS_Biology/PMC13089896/pbio.3003381.s020.xlsx", "S1G Fig ", 1, 20, 10, 32, "S1G Fig C10:32", out)

    # 8. PMC13623151: Simulation4 == Simulation5 SpatialGlue + AMI/NMI +0.001
    phead("PMC13623151", out)
    dump_block(X2 / "PLOS_Biology/PMC13623151/pbio.3003690.s014.xlsx", "Sheet1", 1, 24, 1, 10, "s014 Sheet1", out)

    # 9. PMC13375009: Fig 2 == Fig 6 & Fig 3 IFNβ vs Fig 4 Δ134-280 (+1 offset!)
    phead("PMC13375009", out)
    f = X2 / "PLOS_Biology/PMC13375009/pbio.3003881.s007.xlsx"
    dump_block(f, "Figure 2", 1, 10, 1, 8, "Fig 2 R1:10", out)
    dump_block(f, "Figure 2", 84, 94, 1, 8, "Fig 2 R84:94", out)
    dump_block(f, "Figure 6", 30, 44, 1, 8, "Fig 6 R30:44", out)
    dump_block(f, "Figure  3", 52, 62, 6, 13, "Fig 3 R52:62", out)
    dump_block(f, "Figure 4", 8, 18, 1, 8, "Fig 4 R8:18", out)

    # 10. PMC13537684: 2A & 6C F6_SYM (16/16!) + S1A F4c + 1F vs 2G
    phead("PMC13537684", out)
    f = X2 / "PLOS_Biology/PMC13537684/pbio.3003649.s013.xlsx"
    dump_block(f, "2A", 1, 10, 1, 10, "2A", out)
    dump_block(f, "6C", 1, 20, 1, 8, "6C", out)
    dump_block(f, "S1A", 12, 22, 1, 10, "S1A R12:22", out)

    # 11. PMC13432146, PMC12981561, PMC13229367, PMC13795799, PMC12875582, PMC12818735
    phead("PMC13432146", out)
    f = X2 / "PLOS_Biology/PMC13432146/pbio.3003923.s021.xlsx"
    dump_block(f, "Fig 7", 1, 12, 40, 46, "Fig 7 AN:AT", out)
    dump_block(f, "Fig 7", 1, 12, 68, 74, "Fig 7 BP:BV", out)
    dump_block(f, "Fig 7", 1, 12, 86, 92, "Fig 7 CH:CN", out)

    phead("PMC13229367", out)
    dump_block(X2 / "PLOS_Biology/PMC13229367/pbio.3003811.s016.xlsx", "Figure S1", 1, 14, 1, 16, "Fig S1 R1:14", out)
    dump_block(X2 / "PLOS_Biology/PMC13229367/pbio.3003811.s016.xlsx", "Figure S1", 28, 42, 1, 16, "Fig S1 R28:42", out)

    phead("PMC13795799", out)
    f = X2 / "PLOS_Biology/PMC13795799/pbio.3004123.s020.xlsx"
    dump_block(f, "Fig 1. c", 1, 12, 1, 20, "Fig 1c", out)
    dump_block(f, "Fig 1. g", 1, 12, 1, 20, "Fig 1g", out)

    phead("PMC12875582", out)
    dump_block(X2 / "PLOS_Biology/PMC12875582/pbio.3003609.s022.xlsx", "Panel I", 1, 18, 1, 8, "Panel I", out)
    dump_block(X2 / "PLOS_Biology/PMC12875582/pbio.3003609.s027.xlsx", "Panel K", 1, 18, 1, 6, "Panel K", out)

    phead("PMC12818735", out)
    dump_block(X2 / "PLOS_Biology/PMC12818735/pbio.3003594.s015.xlsx", " S8 Table", 1, 6, 1, 18, "S8 Table headers", out)
    dump_block(X2 / "PLOS_Biology/PMC12818735/pbio.3003594.s015.xlsx", " S8 Table", 440, 448, 1, 6, "S8 Table ADHD R440:448", out)
    dump_block(X2 / "PLOS_Biology/PMC12818735/pbio.3003594.s015.xlsx", " S8 Table", 691, 699, 14, 18, "S8 Table TS R691:699", out)

    out_p = BASE / "results/verify_part2_wave3.txt"
    out_p.write_text("\n".join(out), encoding="utf-8")
    print(f"Wrote {len(out)} lines to {out_p}")

if __name__ == "__main__":
    main()
