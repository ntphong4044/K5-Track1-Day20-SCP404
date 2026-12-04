"""Chặng 2 · tính toàn bộ metric, 5 ngã rẽ, số cho dashboard.

Chạy:  python work/analysis/metrics.py
Ghi ra work/analysis/out/: metrics.json + các bảng đã tổng hợp (không có chữ người học).
"""
import json
import random
import numpy as np
import pandas as pd
from common import *

D = load()
L, S, V, E, C, A, NE, NV = [D[k] for k in "L S V E C A NE NV".split()]
P = pair_table(E, V)
M = {}  # mọi con số đưa vào bài

ALL = set(L.ma_hv)
R = real_ids(L)                         # N1 phương án chọn
R_keep_unl = real_ids(L, drop_unlabeled=False)
LAST_FULL_WEEK = pd.Period("2026-11-23", "W-SUN")


def pct(a, b):
    return round(100 * a / b, 1) if b else None


# =========================================================================
# Hoạt động theo ngày (dùng chung cho N2, N5, retention, phân nhóm)
# =========================================================================
played = E[(E.su_kien == "video_segments_flushed") & E.cac_doan_da_xem.notna()]
learn_events = pd.concat([
    played[["ma_hv", "ts", "day"]].assign(src="video_play"),
    C[C.tpl == "tu_viet"][["ma_hv", "ts", "day"]].assign(src="chat_tu_viet"),
    C[C.tpl != "tu_viet"][["ma_hv", "ts", "day"]].assign(src="chat_nut"),
    NV[NV.su_kien.isin(["so_hieu_bai_reviewed", "so_hieu_bai_nghe_lai"])][["ma_hv", "ts", "day"]].assign(src="notebook"),
])
any_events = pd.concat([learn_events,
                        S[["ma_hv", "ts", "day"]].assign(src="app"),
                        E[["ma_hv", "ts", "day"]].assign(src="video_any"),
                        A[["ma_hv", "ts", "day"]].assign(src="classmate_shown"),
                        NV[["ma_hv", "ts", "day"]].assign(src="notebook_any")])


def active_ids(ids, start=None, end=DATA_END, events=any_events):
    x = events[events.ma_hv.isin(ids)]
    if start is not None:
        x = x[x.ts >= start]
    x = x[x.ts <= end]
    return set(x.ma_hv)


# =========================================================================
# N1 · Lọc tài khoản
# =========================================================================
grp = L.groupby("nhom_lop").agg(tai_khoan=("ma_hv", "size"))
grp["hoat_dong_tu_07_10"] = [len(active_ids(set(L[L.nhom_lop == g].ma_hv), WINDOW_START)) for g in grp.index]
grp["tin_chat"] = C.merge(L, on="ma_hv").groupby("nhom_lop").size().reindex(grp.index).fillna(0).astype(int)
grp["su_kien_video"] = E.merge(L, on="ma_hv").groupby("nhom_lop").size().reindex(grp.index).fillna(0).astype(int)
grp["tin_chat_moi_nguoi_hd"] = (grp.tin_chat / grp.hoat_dong_tu_07_10.replace(0, np.nan)).round(1)
grp.sort_values("tai_khoan", ascending=False).to_csv(OUT / "n1_nhom_tai_khoan.csv")
M["n1_groups"] = grp.reset_index().to_dict("records")


def headline(ids):
    act = active_ids(ids, WINDOW_START)
    p = P[P.ma_hv.isin(act) & P.dur.notna()]
    c = C[C.ma_hv.isin(act) & (C.ts >= WINDOW_START)]
    tv = set(c[c.tpl == "tu_viet"].ma_hv)
    return dict(active=len(act), pairs=len(p), complete_pct=pct(p.complete.sum(), len(p)),
                ai_selfwrite_users=len(tv), ai_selfwrite_pct=pct(len(tv), len(act)),
                msgs=len(c), msgs_per_active=round(len(c) / len(act), 2))


M["n1"] = {"A_bo_dev_coach_khongghi": headline(R),
           "B_bo_dev_coach_giu_khongghi": headline(R_keep_unl),
           "C_khong_loc": headline(ALL)}

# =========================================================================
# N2 · Ai là người hoạt động, trong khoảng nào
# =========================================================================
act_win = active_ids(R, WINDOW_START)             # chọn
act_full = active_ids(R)                          # bỏ
act_win_learn = active_ids(R, WINDOW_START, events=learn_events)
act_session = set(S[(S.ts >= WINDOW_START) & S.ma_hv.isin(R)].ma_hv)
chat_only_ever = (set(C.ma_hv) & R) - set(E.ma_hv) - set(S.ma_hv) - set(A.ma_hv) - set(NV.ma_hv)
tv_win = set(C[(C.tpl == "tu_viet") & (C.ts >= WINDOW_START)].ma_hv) & R
tv_full = set(C[C.tpl == "tu_viet"].ma_hv) & R
M["n2"] = dict(
    active_window=len(act_win), active_full=len(act_full),
    active_window_learning_action=len(act_win_learn), active_window_has_session=len(act_session),
    chat_only_ever=len(chat_only_ever),
    chat_only_dates=C[C.ma_hv.isin(chat_only_ever)].day.dt.strftime("%d/%m").value_counts().to_dict(),
    ai_pct_window=pct(len(tv_win & act_win), len(act_win)),
    ai_pct_full=pct(len(tv_full & act_full), len(act_full)),
    ai_pct_full_numer=len(tv_full & act_full), ai_pct_window_numer=len(tv_win & act_win),
    ai_pct_learn=pct(len(tv_win & act_win_learn), len(act_win_learn)),
)
ACTIVE = act_win

# =========================================================================
# N3 · Xem hết
# =========================================================================
p = P[P.ma_hv.isin(ACTIVE) & P.dur.notna()].copy()
pl = p[p.uniq_sec > 0]
opens_ended = E[E.ma_hv.isin(ACTIVE) & E.video.isin(V[V.do_dai_giay.notna()].video)]
n_open = (opens_ended.su_kien == "video_opened").sum()
n_end = (opens_ended.su_kien == "video_ended").sum()
M["n3"] = dict(
    pairs_opened=len(p), pairs_played=len(pl), pairs_zero_play=int((p.uniq_sec == 0).sum()),
    videos_no_duration=int(V.do_dai_giay.isna().sum()),
    pairs_no_duration=int((P.ma_hv.isin(ACTIVE) & P.dur.isna()).sum()),
    cov80_opened=pct(p.complete.sum(), len(p)), cov80_played=pct(pl.complete.sum(), len(pl)),
    n_cov80=int(p.complete.sum()),
    ended_opened=pct(p.has_ended.sum(), len(p)), n_ended=int(p.has_ended.sum()),
    raw80_opened=pct((p.raw_ratio >= .8).sum(), len(p)),
    cov90_opened=pct((p.coverage >= .9).sum(), len(p)), cov50_opened=pct((p.coverage >= .5).sum(), len(p)),
    per_open_ended=pct(n_end, n_open), n_open=int(n_open), n_end_events=int(n_end),
    ended_not_cov80=int((p.has_ended & ~p.complete).sum()),
    ended_not_cov80_seek=int((p.has_ended & ~p.complete & p.seek_to_end).sum()),
    cov80_no_ended=int((~p.has_ended & p.complete).sum()),
    raw_over_100=int((p.raw_ratio > 1).sum()), raw_ratio_max=round(float(p.raw_ratio.max()), 2),
    raw80_not_cov80=int(((p.raw_ratio >= .8) & ~p.complete).sum()),
    persons_any_complete=int(p.groupby("ma_hv").complete.any().sum()),
    persons_with_pairs=int(p.ma_hv.nunique()),
)
M["n3"]["persons_any_complete_pct_active"] = pct(M["n3"]["persons_any_complete"], len(ACTIVE))
pe = p.groupby("ma_hv").has_ended.any()
M["n3"]["persons_any_ended"] = int(pe.sum())

# Kiểm tay: 10 cặp ngẫu nhiên (seed 20) trong cặp đã phát > 0 giây và cả cặp 0 giây
rng = random.Random(20)
sample = p.sample(10, random_state=20)[["ma_hv", "video", "dur", "uniq_sec", "raw_sec", "coverage", "has_ended", "seek_to_end", "complete"]]
sample.round(3).to_csv(OUT / "n3_kiem_tay_10_cap.csv", index=False)
with open(OUT / "n3_kiem_tay_10_cap_trace.txt", "w") as f:
    for _, r in sample.iterrows():
        g = E[(E.ma_hv == r.ma_hv) & (E.video == r.video)].sort_values("ts")
        f.write(f"\n=== {r.ma_hv} × {r.video} | dài {r.dur}s | luật: phủ {r.coverage:.1%} → {'HẾT' if r.complete else 'chưa'}\n")
        for _, e in g.iterrows():
            extra = {k: e[k] for k in ["mo_tu_giay", "cac_doan_da_xem", "ly_do_ghi", "tua_tu_giay", "tua_den_giay"] if pd.notna(e[k])}
            f.write(f"  {e.thoi_diem_vn} {e.su_kien} {extra}\n")

# =========================================================================
# N4 · Người dùng Sổ hiểu bài
# =========================================================================
act_post = active_ids(R, NOTEBOOK_LAUNCH)
nb_open = set(NV[NV.su_kien == "so_hieu_bai_opened"].ma_hv) & R
nb_write = (set(NE.ma_hv) | set(NV[NV.su_kien == "so_hieu_bai_reviewed"].ma_hv)) & R
nb_rewrite = set(NE[NE.so_lan_nho_nhan_xet >= 2].ma_hv) & R
real_accounts = len(R)
M["n4"] = dict(
    active_since_launch=len(act_post), active_window=len(ACTIVE), accounts=real_accounts,
    openers=len(nb_open), writers=len(nb_write), rewriters=len(nb_rewrite),
    write_over_post=pct(len(nb_write), len(act_post)), open_over_post=pct(len(nb_open), len(act_post)),
    write_over_window=pct(len(nb_write), len(ACTIVE)), write_over_accounts=pct(len(nb_write), real_accounts),
    open_over_accounts=pct(len(nb_open), real_accounts),
    entries=int(NE.ma_hv.isin(R).sum()), entries_rewritten=int((NE.ma_hv.isin(R) & (NE.so_lan_nho_nhan_xet >= 2)).sum()),
    writers_without_open=len(nb_write - nb_open),
)

# =========================================================================
# N5 · Thế nào là quay lại · và retention
# =========================================================================
sess = S[(S.su_kien == "session_started") & S.ma_hv.isin(ACTIVE) & (S.ts >= WINDOW_START)]
ses_n = sess.groupby("ma_hv").size()
days_any = any_events[any_events.ma_hv.isin(ACTIVE) & (any_events.ts >= WINDOW_START)].groupby("ma_hv").day.nunique()
days_learn = learn_events[learn_events.ma_hv.isin(ACTIVE) & (learn_events.ts >= WINDOW_START)].groupby("ma_hv").day.nunique()
# phiên "kéo dài": dấu vết video rải ở nhiều ngày nhưng chỉ có 1 lần session_started
multi = pd.DataFrame({"ses": ses_n, "days": days_any}).fillna(0)
M["n5"] = dict(
    users=len(ACTIVE),
    ret_by_sessions=pct((ses_n >= 2).sum(), len(ACTIVE)), n_ret_sessions=int((ses_n >= 2).sum()),
    ret_by_days=pct((days_any >= 2).sum(), len(ACTIVE)), n_ret_days=int((days_any >= 2).sum()),
    ret_by_learn_days=pct((days_learn >= 2).sum(), len(ACTIVE)), n_ret_learn_days=int((days_learn >= 2).sum()),
    median_sessions=float(ses_n.reindex(list(ACTIVE)).fillna(0).median()),
    median_days=float(days_any.median()), mean_sessions=round(float(ses_n.reindex(list(ACTIVE)).fillna(0).mean()), 2),
    mean_days=round(float(days_any.mean()), 2),
    users_1session_multiday=int(((multi.ses <= 1) & (multi.days >= 2)).sum()),
    users_no_session=int((multi.ses == 0).sum()),
    users_more_sessions_than_days=int((multi.ses > multi.days).sum()),
)

# Retention theo tuần, mốc = tuần có hành động học đầu tiên
le = learn_events[learn_events.ma_hv.isin(R) & (learn_events.ts >= WINDOW_START)].copy()
le["wk"] = le.day.dt.to_period("W-SUN")
first_wk = le.groupby("ma_hv").wk.min()
wk_sets = le.groupby("ma_hv").wk.agg(set)
ret_rows = []
for k in (1, 2):
    elig = first_wk[first_wk + k <= LAST_FULL_WEEK]
    back = sum(1 for u, w in elig.items() if (w + k) in wk_sets[u])
    ret_rows.append(dict(ky=f"tuan_{k}", mau_so=len(elig), quay_lai=back, pct=pct(back, len(elig))))
M["retention"] = ret_rows
# theo cohort tuần (cho dashboard)
coh = []
for w in sorted(first_wk.unique()):
    us = first_wk[first_wk == w].index
    row = dict(cohort=str(w.start_time.date()), n=len(us))
    for k in (1, 2, 3):
        if w + k <= LAST_FULL_WEEK:
            row[f"tuan_{k}"] = pct(sum((w + k) in wk_sets[u] for u in us), len(us))
    coh.append(row)
pd.DataFrame(coh).to_csv(OUT / "retention_cohort_tuan.csv", index=False)

# Retention phương án bỏ: "quay lại" = có session_started ở tuần sau
s2 = S[(S.su_kien == "session_started") & S.ma_hv.isin(R) & (S.ts >= WINDOW_START)].copy()
s2["wk"] = s2.day.dt.to_period("W-SUN")
s_first = s2.groupby("ma_hv").wk.min(); s_sets = s2.groupby("ma_hv").wk.agg(set)
elig = s_first[s_first + 1 <= LAST_FULL_WEEK]
M["retention_by_session"] = dict(mau_so=len(elig), quay_lai=int(sum((w + 1) in s_sets[u] for u, w in elig.items())))
M["retention_by_session"]["pct"] = pct(M["retention_by_session"]["quay_lai"], len(elig))

# =========================================================================
# Activation
# =========================================================================
start = le.groupby("ma_hv").ts.min()
comp_ts = P[P.complete & P.ma_hv.isin(R)].copy()
# thời điểm hoàn thành ≈ thời điểm dấu vết cuối của cặp người×video đó (cận trên)
last_ts = E.groupby(["ma_hv", "video"]).ts.max()
comp_ts["done_ts"] = [last_ts[(a, b)] for a, b in zip(comp_ts.ma_hv, comp_ts.video)]
first_done = comp_ts.groupby("ma_hv").done_ts.min()
elig = start[start <= DATA_END - pd.Timedelta(days=7)]
act7 = sum(1 for u, t in elig.items() if u in first_done and first_done[u] <= t + pd.Timedelta(days=7))
ever = sum(1 for u in elig.index if u in first_done)
M["activation"] = dict(mau_so=len(elig), activated_7d=act7, pct_7d=pct(act7, len(elig)),
                       activated_ever=ever, pct_ever=pct(ever, len(elig)))
# phương án bỏ: mốc = ngày tạo tài khoản
created = pd.to_datetime(L.set_index("ma_hv").ngay_tao_tai_khoan)
elig_c = [u for u in R if created[u] <= DATA_END - pd.Timedelta(days=7)]
act7_c = sum(1 for u in elig_c if u in first_done and first_done[u] <= created[u] + pd.Timedelta(days=7))
M["activation_from_created"] = dict(mau_so=len(elig_c), activated_7d=act7_c, pct=pct(act7_c, len(elig_c)))

# =========================================================================
# North Star, chỉ báo sớm, canh chừng
# =========================================================================
comp_ts["wk"] = comp_ts.done_ts.dt.to_period("W-SUN")
tvc = C[(C.tpl == "tu_viet") & C.ma_hv.isin(R)].copy(); tvc["wk"] = tvc.day.dt.to_period("W-SUN")
nbw = NE[NE.ma_hv.isin(R)].copy(); nbw["wk"] = nbw.day.dt.to_period("W-SUN")
wa = any_events[any_events.ma_hv.isin(R) & (any_events.ts >= WINDOW_START)].copy(); wa["wk"] = wa.day.dt.to_period("W-SUN")
weeks = sorted(w for w in wa.wk.unique() if w <= LAST_FULL_WEEK)
ns = []
for w in weeks:
    act_w = set(wa[wa.wk == w].ma_hv)
    comp_w = set(comp_ts[comp_ts.wk == w].ma_hv)
    activeL = set(tvc[tvc.wk == w].ma_hv) | set(nbw[nbw.wk == w].ma_hv)
    ns.append(dict(tuan=str(w.start_time.date()), hoat_dong=len(act_w), xem_het_1_video=len(comp_w),
                   xem_het_va_chu_dong=len(comp_w & activeL),
                   pct_xem_het=pct(len(comp_w), len(act_w))))
pd.DataFrame(ns).to_csv(OUT / "north_star_tuan.csv", index=False)
M["north_star_weekly"] = ns

lat = C[C.ma_hv.isin(R) & C.do_tre_ms.notna()].copy(); lat["wk"] = lat.day.dt.to_period("W-SUN")
M["latency"] = dict(p50=float(lat.do_tre_ms.median()), p90=float(lat.do_tre_ms.quantile(.9)), n=len(lat))
M["latency_weekly"] = lat.groupby(lat.wk.astype(str)).do_tre_ms.quantile(.9).round(0).to_dict()

# =========================================================================
# Trợ giảng AI
# =========================================================================
cw = C[C.ma_hv.isin(ACTIVE) & (C.ts >= WINDOW_START)]
M["ai"] = dict(
    msgs=len(cw), tu_viet=int((cw.tpl == "tu_viet").sum()), nut_slide=int((cw.tpl == "nut_slide").sum()),
    nut_chon_sai=int((cw.tpl == "nut_chon_sai").sum()), chep_goi_y=int((cw.tpl == "chep_goi_y").sum()),
    users_any=cw.ma_hv.nunique(), users_tu_viet=cw[cw.tpl == "tu_viet"].ma_hv.nunique(),
    users_only_button=int(cw.ma_hv.nunique() - cw[cw.tpl == "tu_viet"].ma_hv.nunique()),
    pct_any=pct(cw.ma_hv.nunique(), len(ACTIVE)),
    pct_tu_viet=pct(cw[cw.tpl == "tu_viet"].ma_hv.nunique(), len(ACTIVE)),
    replies=int((cw.kieu == "reply").sum()), mentions=int((cw.kieu == "mention").sum()),
)
# tỷ lệ trả lời bạn học AI: lời AI hiện ra (06) → người học có reply lời đó (05)
aw = A[A.ma_hv.isin(ACTIVE) & (A.ts >= WINDOW_START)]
shown = aw.drop_duplicates(["ma_hv", "loi_ai_ma"])
rep = cw[cw.dang_tra_loi_loi_ai_ma.notna()].drop_duplicates(["ma_hv", "dang_tra_loi_loi_ai_ma"])
M["ai"]["classmate_lines_shown"] = len(shown)
M["ai"]["classmate_lines_replied"] = len(rep)
M["ai"]["classmate_reply_pct"] = pct(len(rep), len(shown))
M["ai"]["users_shown_classmate"] = shown.ma_hv.nunique()
M["ai"]["users_replied_classmate"] = rep.ma_hv.nunique()
M["ai"]["by_agent_shown"] = aw.agent.value_counts().to_dict()
# câu hỏi trùng nguyên văn ở ≥3 người (nghi chép câu gợi ý)
t = cw[cw.tpl == "tu_viet"].copy(); t["norm"] = t.cau_hoc_vien_viet.str.strip().str.lower()
dup = t.groupby("norm").ma_hv.nunique()
dup_texts = set(dup[(dup >= 3) & (dup.index.str.len() >= 25)].index)
M["ai"]["suspect_copied_msgs"] = int(t.norm.isin(dup_texts).sum())
M["ai"]["suspect_copied_texts"] = len(dup_texts)
# giờ trong ngày
M["ai"]["hour_dist"] = cw.ts.dt.hour.value_counts().sort_index().to_dict()
# scatter vị trí × ngày học (không chữ)
cw[["ngay_hoc", "vi_tri_trong_video_giay", "tpl", "kieu"]].to_csv(OUT / "ai_vi_tri_ngay_hoc.csv", index=False)

# =========================================================================
# Video bỏ dở ở đâu (đường còn xem theo % độ dài)
# =========================================================================
grid = np.arange(0, 101, 2)
surv = []
for _, r in pl.iterrows():
    pts = [any(a <= g / 100 * r.dur <= b for a, b in r.merged) for g in grid]
    surv.append(pts)
surv = np.array(surv)
drop = pd.DataFrame({"phan_tram_video": grid, "ti_le_cap_da_xem_moc": surv.mean(0).round(4),
                     "so_cap": surv.sum(0)})
drop.to_csv(OUT / "video_bo_do.csv", index=False)
M["video_dropoff"] = {int(g): float(v) for g, v in zip(grid[::10], surv.mean(0)[::10].round(3))}
# theo ngày học
byday = p.groupby("ngay_hoc").agg(cap=("video", "size"), xem_het=("complete", "mean"), nguoi=("ma_hv", "nunique")).round(3)
byday.to_csv(OUT / "video_theo_ngay_hoc.csv")
# Nội dung ngày học N được xem vào ngày nào (nhịp)
first_view = p.groupby(["ngay_hoc"]).first_day.agg(["min", "median"])
pp = p.copy(); pp["dow"] = pp.first_day.dt.day_name()
M["video_dow"] = pp.dow.value_counts().to_dict()

# =========================================================================
# Sổ hiểu bài theo ngày từ 17/11
# =========================================================================
nv = NV[NV.ma_hv.isin(R)]
daily = pd.DataFrame({
    "mo_so": nv[nv.su_kien == "so_hieu_bai_opened"].groupby("day").ma_hv.nunique(),
    "viet_nhan_xet": nv[nv.su_kien == "so_hieu_bai_reviewed"].groupby("day").ma_hv.nunique(),
    "viet_lai": nv[(nv.su_kien == "so_hieu_bai_reviewed") & (nv.lan_nho_nhan_xet >= 2)].groupby("day").ma_hv.nunique(),
}).fillna(0).astype(int)
daily.index = daily.index.strftime("%d/%m")
daily.to_csv(OUT / "so_hieu_bai_theo_ngay.csv")
M["notebook_events"] = nv.su_kien.value_counts().to_dict()
M["notebook_che_do"] = NE[NE.ma_hv.isin(R)].che_do.value_counts().to_dict()
M["notebook_on_tap_answered"] = int(NE[NE.ma_hv.isin(R)].tra_loi_khi_on_tap.notna().sum())

# =========================================================================
# Giả thuyết H1, H2 (H3 ở Chặng 3)
# =========================================================================
pl2 = pl.copy(); pl2["ai"] = pl2.ma_hv.isin(tv_win)
h1 = pl2.groupby("ai").agg(cap=("video", "size"), nguoi=("ma_hv", "nunique"), xem_het=("complete", "mean"))
pers = pl2.groupby(["ma_hv", "ai"]).complete.mean().reset_index().groupby("ai").complete.median()
M["h1"] = dict(pair_level={str(k): dict(cap=int(v.cap), nguoi=int(v.nguoi), pct=round(100 * v.xem_het, 1)) for k, v in h1.iterrows()},
               person_median={str(k): round(100 * v, 1) for k, v in pers.items()})
# H2: người viết sổ có quay lại tuần sau nhiều hơn? (chỉ xét người hoạt động tuần 16–22/11)
w16 = pd.Period("2026-11-16", "W-SUN"); w23 = w16 + 1
a16 = set(le[le.wk == w16].ma_hv); a23 = set(le[le.wk == w23].ma_hv)
nbw16 = set(NV[(NV.su_kien == "so_hieu_bai_reviewed") & (NV.day.dt.to_period("W-SUN") == w16)].ma_hv) & a16
h2 = {}
for nm, grp_ in [("viet_so", nbw16), ("khong_viet", a16 - nbw16)]:
    h2[nm] = dict(n=len(grp_), quay_lai=len(grp_ & a23), pct=pct(len(grp_ & a23), len(grp_)))
# so sánh công bằng hơn: chỉ người cũng xem hết ≥1 video tuần đó
c16 = set(comp_ts[comp_ts.wk == w16].ma_hv)
for nm, grp_ in [("viet_so_va_xem_het", nbw16 & c16), ("xem_het_khong_viet", (a16 - nbw16) & c16)]:
    h2[nm] = dict(n=len(grp_), quay_lai=len(grp_ & a23), pct=pct(len(grp_ & a23), len(grp_)))
M["h2"] = h2

# =========================================================================
# Nhịp: ngày trong tuần, giờ (sau lọc)
# =========================================================================
la = learn_events[learn_events.ma_hv.isin(ACTIVE) & (learn_events.ts >= WINDOW_START)]
M["rhythm"] = dict(
    dow_learn_days=la.drop_duplicates(["ma_hv", "day"]).day.dt.day_name().value_counts().to_dict(),
    hour=la.ts.dt.hour.value_counts().sort_index().to_dict(),
)
uw = la.copy(); uw["wk"] = uw.day.dt.to_period("W-SUN")
dpw = uw.groupby(["ma_hv", "wk"]).day.nunique()
M["rhythm"]["days_per_active_week_median"] = float(dpw.median())
M["rhythm"]["days_per_active_week_mean"] = round(float(dpw.mean()), 2)
M["rhythm"]["share_weeks_1day"] = pct((dpw == 1).sum(), len(dpw))
# độ trễ: ngày học N được xem lần đầu vào ngày nào (cohort AI20K Level 3-4)
lv = set(L[L.nhom_lop == "AI20K Level 3-4"].ma_hv)
q = p[p.ma_hv.isin(lv)].groupby("ngay_hoc").first_day.agg(lambda s: s.dt.strftime("%d/%m").value_counts().head(3).to_dict())
M["rhythm"]["level34_first_view_dates_by_ngay_hoc"] = {int(k): v for k, v in q.items()}

json.dump(M, open(OUT / "metrics.json", "w"), ensure_ascii=False, indent=1, default=str)
print(json.dumps({k: M[k] for k in ["n1", "n2", "n3", "n4", "n5", "retention", "retention_by_session", "activation",
                                     "activation_from_created", "latency", "ai", "h1", "h2", "video_dropoff"]},
                 ensure_ascii=False, indent=1, default=str))
