"""Chặng 3 · gom nhãn model (Claude Opus 5.5 qua Claude Code) thành work/3-labeling/labels.csv.

Đầu vào: các file nhãn thô (chỉ mã tin + nhãn) trong thư mục tạm do model ghi khi đọc từng lô.
Đầu ra: labels.csv chỉ có mã tin và nhãn, không chép chữ người học.
"""
import sys
import pandas as pd
from common import *

src = sys.argv[1]
B = dict(kn="khai_niem", gtl="giai_thich_lai", lb="lam_bai", ad="ap_dung", td="trao_doi_y",
         dh="dinh_huong", al="app_lop", kh="khong_hoc")
WHY = dict(coc_loc="không có nội dung", ngoai_bai="ngoài bài / phiếm / thử phá / dò hệ thống",
           dap_ngan="đáp ngắn, không lý do", tu_hoi="tự hỏi về bài hoặc lớp",
           hoi_sau="nối lượt trước, đào sâu cùng ý", neu_y_rieng="nêu ý có lý do/ví dụ/so sánh",
           bam_nut="nghi chép văn bản có sẵn (luật 10)")
TPL_WHY = dict(nut_slide="câu mẫu nút bôi đen slide (luật 1)", nut_chon_sai="câu mẫu nút chọn sai (luật 1)",
               nut_chua_ro_y="câu mẫu 'Mình chưa rõ ý' (luật 1)", chep_goi_y="chép nguyên câu gợi ý slide (luật 10)")
TPL_B = dict(nut_slide="khai_niem", nut_chon_sai="lam_bai", nut_chua_ro_y="khai_niem", chep_goi_y="khai_niem")
B_OVERRIDE = {"T01754": "ap_dung", "T01756": "ap_dung", "T00712": "ap_dung"}   # chép gợi ý nhưng hỏi cách làm


def readtxt(name):
    rows = [l.split() for l in open(f"{src}/{name}") if l.strip()]
    return {r[0]: r[1:] for r in rows}


C = load()["C"].set_index("ma_tin")
out = []


def add(ids, scope, ver, manual, with_b=True):
    for t in ids:
        tpl = C.loc[t, "tpl"]
        if tpl.startswith("nut_") or (tpl != "tu_viet" and t not in manual):
            a, b, why = "bam_nut", TPL_B[tpl], TPL_WHY[tpl]
        else:
            m = manual[t]
            a = m[0]
            b = B[m[1]] if len(m) > 1 else (TPL_B.get(tpl, "") if tpl != "tu_viet" else "")
            why = TPL_WHY.get(tpl, WHY[a]) if a == "bam_nut" else WHY[a]
        b = B_OVERRIDE.get(t, b)
        out.append(dict(ma_tin=t, pham_vi=scope, phien_ban=ver, nhan_A=a, nhan_B=b if with_b else "", ly_do_ngan=why))


s300 = pd.read_csv(f"{src}/sample300.csv", dtype=str).ma_tin
add(s300, "mau300", "v1", readtxt("lab_v1_manual.txt"))
hand = read("hand_label_sheet.csv", dtype=str).ma_tin
add(hand, "phieu30", "v1", readtxt("lab_v1_hand30.txt"))
try:
    add(hand, "phieu30", "v2", readtxt("lab_v2_hand30.txt"))
except FileNotFoundError:
    pass
pro = ["HV2F457E", "HVFE6ABE", "HV949369", "HV34D7BF"]
pro_ids = C[C.ma_hv.isin(pro)].index
add(pro_ids, "pro_user", "v1", readtxt("lab_pro.txt"), with_b=False)
L = pd.DataFrame(out)
L.to_csv(ROOT / "work/3-labeling/labels.csv", index=False)
print(L.groupby(["pham_vi", "phien_ban"]).size())
print(L[L.pham_vi == "mau300"].nhan_A.value_counts())
