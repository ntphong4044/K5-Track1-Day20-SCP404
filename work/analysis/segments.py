"""Chặng 4 · phân nhóm theo số đếm hành vi, so 3 tính năng, hồ sơ 4 pro user.

Chạy sau metrics.py. Ghi ra out/segments*.csv, out/pro_users.csv, out/segments.json.
"""
import json
import pandas as pd
from common import *

exec(open(Path(__file__).with_name("metrics.py")).read().split("# =========================================================================\n# N1")[0])
ACTIVE = active_ids(R, WINDOW_START)
P_ = P[P.ma_hv.isin(ACTIVE) & P.dur.notna()]

le = learn_events[learn_events.ma_hv.isin(ACTIVE) & (learn_events.ts >= WINDOW_START)].copy()
le["wk"] = le.day.dt.to_period("W-SUN")
cw = C[C.ma_hv.isin(ACTIVE) & (C.ts >= WINDOW_START)]
U = pd.DataFrame(index=sorted(ACTIVE))
U["ngay_hoc_thuc"] = le.groupby("ma_hv").day.nunique()           # số ngày có hành động học
U["tuan_hoc"] = le.groupby("ma_hv").wk.nunique()
U["tin_tu_viet"] = cw[cw.tpl == "tu_viet"].groupby("ma_hv").size()
U["tra_loi_ban_hoc_ai"] = cw[cw.kieu == "reply"].groupby("ma_hv").size()
U["tin_nut"] = cw[cw.tpl != "tu_viet"].groupby("ma_hv").size()
U["y_so_hieu_bai"] = NE[NE.ma_hv.isin(ACTIVE)].groupby("ma_hv").size()
U["mo_so"] = NV[NV.ma_hv.isin(ACTIVE) & (NV.su_kien == "so_hieu_bai_opened")].groupby("ma_hv").size()
U["cap_mo"] = P_.groupby("ma_hv").size()
U["cap_phat"] = P_[P_.uniq_sec > 0].groupby("ma_hv").size()
U["video_xem_het"] = P_[P_.complete].groupby("ma_hv").size()
U["tua_qua_cau_hoi"] = P_[P_.skip_quiz].groupby("ma_hv").size()
U = U.fillna(0)

chu_dong = (U.tin_tu_viet >= 5) | (U.tra_loi_ban_hoc_ai >= 1) | (U.y_so_hieu_bai >= 1)
U["nhom"] = "2 · Học đều"
U.loc[U.ngay_hoc_thuc == 0, "nhom"] = "0 · Mở app, chưa học"
U.loc[U.ngay_hoc_thuc == 1, "nhom"] = "1 · Ghé qua (1 ngày)"
U.loc[(U.ngay_hoc_thuc >= 2) & chu_dong, "nhom"] = "3 · Học chủ động (pro)"

# quay lại tuần sau tuần đầu (không dùng để chia nhóm trực tiếp, nhưng liên quan tới số ngày → ghi chú)
first = le.groupby("ma_hv").wk.min(); wks = le.groupby("ma_hv").wk.agg(set)
U["quay_lai_tuan_1"] = [((first[u] + 1) in wks[u]) if u in first and first[u] + 1 <= LAST_FULL_WEEK else None for u in U.index]

g = U.groupby("nhom")
T = pd.DataFrame({
    "so_nguoi": g.size(),
    "pct_nguoi_hd": (100 * g.size() / len(U)).round(1),
    # Video (không dùng để chia nhóm)
    "video_cap_mo_tb": g.cap_mo.mean().round(1),
    "video_pct_cap_phat_xem_het": (100 * g.video_xem_het.sum() / g.cap_phat.sum()).round(1),
    "video_xem_het_trung_vi": g.video_xem_het.median(),
    "video_pct_nguoi_tua_qua_cau_hoi": (100 * g.apply(lambda d: (d.tua_qua_cau_hoi > 0).mean())).round(1),
    # Trợ giảng AI (tin tự viết dùng để chia nhóm 3 → chỉ mô tả, không kết luận)
    "ai_pct_nguoi_tu_viet": (100 * g.apply(lambda d: (d.tin_tu_viet > 0).mean())).round(1),
    "ai_tin_tu_viet_tb": g.tin_tu_viet.mean().round(1),
    "ai_pct_tin_la_nut": (100 * g.tin_nut.sum() / (g.tin_nut.sum() + g.tin_tu_viet.sum())).round(1),
    "ai_pct_nguoi_tra_loi_ban_hoc": (100 * g.apply(lambda d: (d.tra_loi_ban_hoc_ai > 0).mean())).round(1),
    # Sổ hiểu bài (mở sổ không dùng để chia nhóm; viết ý có dùng)
    "so_pct_nguoi_mo_so": (100 * g.apply(lambda d: (d.mo_so > 0).mean())).round(1),
    "so_pct_nguoi_viet_y": (100 * g.apply(lambda d: (d.y_so_hieu_bai > 0).mean())).round(1),
    "ngay_hoc_thuc_tb": g.ngay_hoc_thuc.mean().round(1),
    "quay_lai_tuan_1_pct": (100 * g.quay_lai_tuan_1.apply(lambda s: s.dropna().astype(bool).mean())).round(1),
    "quay_lai_tuan_1_mau": g.quay_lai_tuan_1.apply(lambda s: int(s.notna().sum())),
})
T.to_csv(OUT / "segments.csv")
print(T.T)

# Nhóm lớp của nhóm pro (kiểm không lẫn test/UAT)
pro_grp = U[U.nhom.str.startswith("3")].join(L.set_index("ma_hv").nhom_lop).nhom_lop.value_counts().to_dict()

# ---- 4 pro user -----------------------------------------------------------
PRO = ["HV2F457E", "HVFE6ABE", "HV949369", "HV34D7BF"]
lab = pd.read_csv(ROOT / "work/3-labeling/labels.csv")
lab = lab[lab.pham_vi == "pro_user"].merge(C[["ma_tin", "ma_hv"]], on="ma_tin")
rows = []
for u in PRO:
    e = le[le.ma_hv == u]
    a = lab[lab.ma_hv == u].nhan_A.value_counts()
    cu = C[C.ma_hv == u]
    rows.append(dict(
        ma_hv=u, nhom_lop=L.set_index("ma_hv").nhom_lop[u], nhom=U.nhom[u],
        ngay_hoc_thuc=int(U.ngay_hoc_thuc[u]), tuan_hoc=int(U.tuan_hoc[u]),
        ngay_dau=str(e.day.min().date()), ngay_cuoi=str(e.day.max().date()),
        gio_hoc_pho_bien=", ".join(f"{h}h" for h in e.ts.dt.hour.value_counts().head(3).index),
        video_cap_mo=int(U.cap_mo[u]), video_xem_het=int(U.video_xem_het[u]),
        ngay_hoc_noi_dung=f"{int(cu.ngay_hoc.min())}–{int(cu.ngay_hoc.max())}",
        tin=len(cu), tin_tu_viet=int((cu.tpl == "tu_viet").sum()), tin_nut=int((cu.tpl != "tu_viet").sum()),
        dang_lam_bai=int(cu.dang_lam_bai.notna().sum()),
        y_so=int(U.y_so_hieu_bai[u]), mo_so=int(U.mo_so[u]),
        **{f"A_{k}": int(a.get(k, 0)) for k in ["coc_loc", "ngoai_bai", "bam_nut", "dap_ngan", "tu_hoi", "hoi_sau", "neu_y_rieng"]},
    ))
PU = pd.DataFrame(rows)
PU["pct_sau"] = (100 * (PU.A_hoi_sau + PU.A_neu_y_rieng) / PU.tin).round(1)
PU.to_csv(OUT / "pro_users.csv", index=False)
print(PU.T)

# So với số đông: phân bố nhãn A trên mẫu 300 (toàn bộ người thật)
m300 = pd.read_csv(ROOT / "work/3-labeling/labels.csv")
m300 = m300[m300.pham_vi == "mau300"].nhan_A.value_counts(normalize=True).mul(100).round(1).to_dict()
json.dump(dict(pro_nhom_lop=pro_grp, segments=T.reset_index().to_dict("records"), mau300_A_pct=m300,
               pro=PU.to_dict("records")), open(OUT / "segments.json", "w"), ensure_ascii=False, indent=1, default=str)
