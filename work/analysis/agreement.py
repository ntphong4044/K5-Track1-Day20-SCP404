"""Chặng 3 · độ khớp người–người, model–người, bảng nhầm lẫn.

Chạy SAU KHI hai người đã điền nhan_nguoi_1, nhan_nguoi_2, nhan_chot trên data/hand_label_sheet.csv.
  python work/analysis/agreement.py            → in kết quả, ghi work/3-labeling/agreement_auto.md
                                                 và chép 3 cột nhãn sang work/3-labeling/hand-labels.csv
  python work/analysis/agreement.py --half1    → chỉ in các tin model v1 gắn sai ở nửa đầu (stt 1–15)
                                                 để sửa prompt; KHÔNG in nửa sau.
"""
import sys
import pandas as pd
from common import *

LABELS = ["coc_loc", "ngoai_bai", "bam_nut", "dap_ngan", "tu_hoi", "hoi_sau", "neu_y_rieng"]
H = read("hand_label_sheet.csv", dtype=str)
for c in ["nhan_nguoi_1", "nhan_nguoi_2", "nhan_chot"]:
    H[c] = H[c].fillna("").str.strip()
if (H[["nhan_nguoi_1", "nhan_nguoi_2", "nhan_chot"]] == "").any().any():
    sys.exit("Phiếu chưa điền đủ nhan_nguoi_1 / nhan_nguoi_2 / nhan_chot cho cả 30 tin.")
bad = set(H[["nhan_nguoi_1", "nhan_nguoi_2", "nhan_chot"]].values.ravel()) - set(LABELS)
if bad:
    sys.exit(f"Nhãn lạ trên phiếu: {bad}")
H["stt"] = H.stt.astype(int)

lab = pd.read_csv(ROOT / "work/3-labeling/labels.csv", dtype=str)
lab = lab[lab.pham_vi == "phieu30"]
for v in ["v1", "v2"]:
    H = H.merge(lab[lab.phien_ban == v][["ma_tin", "nhan_A"]].rename(columns={"nhan_A": f"model_{v}"}), on="ma_tin", how="left")

h1, h2 = H[H.stt <= 15], H[H.stt > 15]

if "--half1" in sys.argv:
    e = h1[h1.model_v1 != h1.nhan_chot]
    print(f"Nửa đầu: model v1 khớp {len(h1) - len(e)}/15")
    print(e[["stt", "ma_tin", "nhan_chot", "model_v1", "ghi_chu"]].to_string(index=False))
    sys.exit()


def agree(a, b):
    n = int((a == b).sum())
    return n, len(a), round(100 * n / len(a), 1)


def kappa(a, b):
    po = (a == b).mean()
    pe = sum((a == k).mean() * (b == k).mean() for k in LABELS)
    return round((po - pe) / (1 - pe), 2) if pe < 1 else None


rows = [("Người 1 với người 2 (trước khi chốt)", H.nhan_nguoi_1, H.nhan_nguoi_2),
        ("Model v1 với nhãn chốt · cả 30", H.model_v1, H.nhan_chot),
        ("Model v1 với nhãn chốt · nửa đầu 1–15 (dùng để sửa)", h1.model_v1, h1.nhan_chot),
        ("Model v1 với nhãn chốt · nửa sau 16–30", h2.model_v1, h2.nhan_chot)]
if H.model_v2.notna().all():
    rows.append(("Model v2 với nhãn chốt · nửa sau 16–30 (đo sau khi sửa)", h2.model_v2, h2.nhan_chot))
    rows.append(("Model v2 với nhãn chốt · cả 30 (tham khảo, nửa đầu đã nhìn khi sửa)", H.model_v2, H.nhan_chot))

md = ["# Độ khớp (tự sinh bởi work/analysis/agreement.py)", "", "| So sánh | Khớp | % | Kappa |", "|---|---|---|---|"]
for name, a, b in rows:
    n, t, p = agree(a, b)
    md.append(f"| {name} | {n}/{t} | {p} | {kappa(a, b)} |")
    print(f"{name}: {n}/{t} = {p}%  kappa={kappa(a, b)}")

cm = pd.crosstab(pd.Categorical(H.nhan_chot, LABELS), pd.Categorical(H.model_v1, LABELS), dropna=False)
md += ["", "## Bảng nhầm lẫn model v1 (hàng = nhãn chốt, cột = model)", "", "| | " + " | ".join(LABELS) + " |",
       "|---" * (len(LABELS) + 1) + "|"]
for k in LABELS:
    md.append(f"| {k} | " + " | ".join(str(int(cm.loc[k, c])) for c in LABELS) + " |")
print(cm)
md += ["", "## Từng nhãn (model v1, cả 30): số tin nhãn chốt là X / model gắn đúng", ""]
for k in LABELS:
    s = H[H.nhan_chot == k]
    if len(s):
        md.append(f"- `{k}`: {int((s.model_v1 == k).sum())}/{len(s)}")
md += ["", "## Tin lệch", "", "| stt | Mã tin | Người 1 | Người 2 | Chốt | Model v1 | Model v2 |", "|---|---|---|---|---|---|---|"]
for _, r in H.iterrows():
    if len({r.nhan_nguoi_1, r.nhan_nguoi_2, r.nhan_chot, r.model_v1}) > 1 or (pd.notna(r.model_v2) and r.model_v2 != r.nhan_chot):
        md.append(f"| {r.stt} | {r.ma_tin} | {r.nhan_nguoi_1} | {r.nhan_nguoi_2} | {r.nhan_chot} | {r.model_v1} | {r.model_v2 if pd.notna(r.model_v2) else ''} |")
(ROOT / "work/3-labeling/agreement_auto.md").write_text("\n".join(md) + "\n")
H[["stt", "ma_tin", "nhan_nguoi_1", "nhan_nguoi_2", "nhan_chot", "ghi_chu"]].fillna("").to_csv(
    ROOT / "work/3-labeling/hand-labels.csv", index=False)
print("Đã ghi work/3-labeling/agreement_auto.md và hand-labels.csv")
