"""Dựng dashboard HTML (chỉ số đã tổng hợp) → work/dashboard/index.html, rồi chụp dashboard.png.

Chạy sau metrics.py và segments.py:  python work/analysis/dashboard.py
"""
import json
import html
import subprocess
import pandas as pd
from common import *

M = json.load(open(OUT / "metrics.json"))
SG = pd.read_csv(OUT / "segments.csv")
DROP = pd.read_csv(OUT / "video_bo_do.csv")
BYDAY = pd.read_csv(OUT / "video_theo_ngay_hoc.csv")
NB = pd.read_csv(OUT / "so_hieu_bai_theo_ngay.csv")
NS = pd.DataFrame(M["north_star_weekly"])
AIPOS = pd.read_csv(OUT / "ai_vi_tri_ngay_hoc.csv")
LAB = pd.read_csv(ROOT / "work/3-labeling/labels.csv")
A300 = LAB[LAB.pham_vi == "mau300"].nhan_A.value_counts()
DASH = ROOT / "work/dashboard"

S1, S2, S3 = "#257de0", "#f47230", "#00b894"   # categorical slots 1–3 (palette tham chiếu, đã kiểm)
GRID, AX, TXT, TXT2 = "#e6e6e6", "#999999", "#191919", "#666666"
esc = html.escape


def fmt(x, d=1):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


# ---------------------------------------------------------------- SVG helpers
class Plot:
    def __init__(self, w, h, xmin, xmax, ymin, ymax, ml=48, mr=16, mt=14, mb=34):
        self.w, self.h, self.ml, self.mr, self.mt, self.mb = w, h, ml, mr, mt, mb
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax
        self.parts = []

    def x(self, v):
        return self.ml + (v - self.xmin) / (self.xmax - self.xmin) * (self.w - self.ml - self.mr)

    def y(self, v):
        return self.h - self.mb - (v - self.ymin) / (self.ymax - self.ymin) * (self.h - self.mt - self.mb)

    def grid_y(self, ticks, fmtf=lambda v: str(v)):
        for t in ticks:
            yy = self.y(t)
            self.parts.append(f'<line x1="{self.ml}" x2="{self.w - self.mr}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="{GRID}" stroke-width="1"/>')
            self.parts.append(f'<text x="{self.ml - 6}" y="{yy + 4:.1f}" text-anchor="end" class="tick">{fmtf(t)}</text>')

    def ticks_x(self, ticks, fmtf=lambda v: str(v)):
        for t in ticks:
            self.parts.append(f'<text x="{self.x(t):.1f}" y="{self.h - self.mb + 16}" text-anchor="middle" class="tick">{fmtf(t)}</text>')
        self.parts.append(f'<line x1="{self.ml}" x2="{self.w - self.mr}" y1="{self.y(self.ymin):.1f}" y2="{self.y(self.ymin):.1f}" stroke="{AX}" stroke-width="1"/>')

    def xlabel(self, s):
        self.parts.append(f'<text x="{(self.ml + self.w - self.mr) / 2}" y="{self.h - 4}" text-anchor="middle" class="axl">{esc(s)}</text>')

    def svg(self, label):
        return f'<svg viewBox="0 0 {self.w} {self.h}" width="100%" role="img" aria-label="{esc(label)}">{"".join(self.parts)}</svg>'


def bar_path(x0, x1, ytop, ybase, r=4):
    r = min(r, (x1 - x0) / 2, max(ybase - ytop, 0))
    return (f"M{x0:.1f},{ybase:.1f} L{x0:.1f},{ytop + r:.1f} Q{x0:.1f},{ytop:.1f} {x0 + r:.1f},{ytop:.1f} "
            f"L{x1 - r:.1f},{ytop:.1f} Q{x1:.1f},{ytop:.1f} {x1:.1f},{ytop + r:.1f} L{x1:.1f},{ybase:.1f} Z")


def table(df, caption):
    head = "".join(f"<th>{esc(str(c))}</th>" for c in df.columns)
    body = "".join("<tr>" + "".join(f"<td>{esc(str(v))}</td>" for v in r) + "</tr>" for r in df.values)
    return f'<details><summary>Bảng số liệu · {esc(caption)}</summary><table><tr>{head}</tr>{body}</table></details>'


# ---------------------------------------------------------------- B1 · Video bỏ dở ở đâu
def chart_dropoff():
    p = Plot(560, 250, 0, 100, 0, 100)
    p.grid_y([0, 25, 50, 75, 100], lambda v: f"{v}%")
    p.ticks_x([0, 20, 40, 60, 80, 100], lambda v: f"{v}%")
    p.xlabel("Vị trí trong video (% độ dài)")
    pts = " ".join(f"{p.x(a):.1f},{p.y(100 * b):.1f}" for a, b in zip(DROP.phan_tram_video, DROP.ti_le_cap_da_xem_moc))
    p.parts.append(f'<polyline points="{pts}" fill="none" stroke="{S1}" stroke-width="2" stroke-linejoin="round"/>')
    for a, b, n in zip(DROP.phan_tram_video, DROP.ti_le_cap_da_xem_moc, DROP.so_cap):
        p.parts.append(f'<circle cx="{p.x(a):.1f}" cy="{p.y(100 * b):.1f}" r="7" fill="transparent"><title>Mốc {a}%: {fmt(100 * b)}% cặp đã phát ({n} cặp)</title></circle>')
    for a in (0, 20, 100):
        b = float(DROP.loc[DROP.phan_tram_video == a, "ti_le_cap_da_xem_moc"].iloc[0])
        p.parts.append(f'<circle cx="{p.x(a):.1f}" cy="{p.y(100 * b):.1f}" r="4" fill="{S1}" stroke="#fff" stroke-width="2"/>')
        p.parts.append(f'<text x="{p.x(a) + (6 if a < 100 else -6):.1f}" y="{p.y(100 * b) - 9:.1f}" text-anchor="{"start" if a < 100 else "end"}" class="lab">{fmt(100 * b, 0)}%</text>')
    return p.svg("Đường còn xem theo vị trí trong video")


def chart_byday():
    d = BYDAY[BYDAY.ngay_hoc <= 15]
    p = Plot(560, 230, 0.5, 15.5, 0, 500)
    p.grid_y([0, 100, 200, 300, 400, 500])
    p.ticks_x(list(range(1, 16)))
    p.xlabel("Ngày học của khoá (nội dung)")
    bw = (p.x(1.5) - p.x(0.5)) - 4
    for _, r in d.iterrows():
        x0 = p.x(r.ngay_hoc) - bw / 2
        p.parts.append(f'<path d="{bar_path(x0, x0 + bw, p.y(r.nguoi), p.y(0))}" fill="{S1}"><title>Ngày học {int(r.ngay_hoc)}: {int(r.nguoi)} người mở video · {fmt(100 * r.xem_het)}% cặp xem hết</title></path>')
    for k in (1, 8, 15):
        r = d[d.ngay_hoc == k].iloc[0]
        p.parts.append(f'<text x="{p.x(k):.1f}" y="{p.y(r.nguoi) - 6:.1f}" text-anchor="middle" class="lab">{int(r.nguoi)}</text>')
    return p.svg("Số người mở video theo ngày học")


# ---------------------------------------------------------------- B2 · Trợ giảng AI
def chart_ai_scatter():
    d = AIPOS.dropna(subset=["vi_tri_trong_video_giay"]).copy()
    d = d[d.ngay_hoc <= 15]
    d["kind"] = d.tpl.map(lambda t: "tu_viet" if t == "tu_viet" else "nut")
    xmax = 480
    d["xv"] = d.vi_tri_trong_video_giay.clip(upper=xmax)
    p = Plot(560, 300, 0, xmax, 0.5, 15.5, ml=40)
    p.grid_y(list(range(1, 16, 2)))
    p.ticks_x([0, 60, 120, 180, 240, 300, 360, 420, 480], lambda v: f"{v // 60}:{v % 60:02d}" if v < 480 else "≥8:00")
    p.xlabel("Vị trí trong video khi gửi tin (phút:giây)")
    import random
    rnd = random.Random(1)
    for kind, col in [("nut", S2), ("tu_viet", S1)]:
        for _, r in d[d.kind == kind].iterrows():
            jy = r.ngay_hoc + rnd.uniform(-0.3, 0.3)
            p.parts.append(f'<circle cx="{p.x(r.xv):.1f}" cy="{p.y(jy):.1f}" r="3" fill="{col}" fill-opacity="0.55" stroke="#fff" stroke-width="0.6"><title>Ngày học {int(r.ngay_hoc)} · giây {int(r.vi_tri_trong_video_giay)} · {"tự viết" if kind == "tu_viet" else "bấm nút / chép gợi ý"}</title></circle>')
    return p.svg("Tin nhắn AI theo vị trí trong video và ngày học")


def chart_labelA():
    order = ["coc_loc", "ngoai_bai", "bam_nut", "dap_ngan", "tu_hoi", "hoi_sau", "neu_y_rieng"]
    tot = A300.sum()
    w, rowh = 560, 28
    parts = []
    for i, k in enumerate(order):
        v = int(A300.get(k, 0)); pc = 100 * v / tot
        y = 8 + i * rowh
        col = S3 if k in ("hoi_sau", "neu_y_rieng") else (S1 if k == "tu_hoi" else "#b5b5b5")
        bw = pc / 35 * (w - 230)
        parts.append(f'<text x="118" y="{y + 15}" text-anchor="end" class="tick">{k}</text>')
        parts.append(f'<path d="M126,{y + 4} h{max(bw - 4, 0):.1f} q4,0 4,4 v8 q0,4 -4,4 h-{max(bw - 4, 0):.1f} Z" fill="{col}"><title>{k}: {v}/{tot} tin ({fmt(pc)}%)</title></path>')
        parts.append(f'<text x="{132 + bw:.1f}" y="{y + 15}" class="lab">{fmt(pc)}% ({v})</text>')
    h = 8 + len(order) * rowh + 6
    return f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Phân bố nhãn A">{"".join(parts)}</svg>'


# ---------------------------------------------------------------- B3 · Sổ hiểu bài
def chart_notebook():
    d = NB.reset_index(drop=True)
    n = len(d)
    p = Plot(560, 250, -0.5, n - 0.5, 0, 50)
    p.grid_y([0, 10, 20, 30, 40, 50])
    p.ticks_x(list(range(0, n, 2)), lambda i: d.day[i])
    p.xlabel("Ngày (từ 17/11, ngày Sổ hiểu bài ra mắt)")
    series = [("mo_so", "Mở sổ", S1), ("viet_nhan_xet", "Viết + nhận xét", S2), ("viet_lai", "Viết lại sau nhận xét", S3)]
    for col, name, c in series:
        pts = " ".join(f"{p.x(i):.1f},{p.y(v):.1f}" for i, v in enumerate(d[col]))
        p.parts.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2" stroke-linejoin="round"/>')
        for i, v in enumerate(d[col]):
            p.parts.append(f'<circle cx="{p.x(i):.1f}" cy="{p.y(v):.1f}" r="7" fill="transparent"><title>{d.day[i]} · {name}: {v} người</title></circle>')
        last = d[col].iloc[-1]
        p.parts.append(f'<circle cx="{p.x(n - 1):.1f}" cy="{p.y(last):.1f}" r="4" fill="{c}" stroke="#fff" stroke-width="2"/>')
    i27 = int(d.index[d.day == "27/11"][0])
    p.parts.append(f'<text x="{p.x(i27) + 8:.1f}" y="{p.y(45) + 4:.1f}" class="lab">27/11: 45 người mở</text>')
    return p.svg("Sổ hiểu bài theo ngày")


def chart_segments():
    d = SG.copy()
    w, rowh = 560, 34
    parts = []
    for i, r in d.iterrows():
        y = 6 + i * rowh
        bw = r.pct_nguoi_hd / 50 * (w - 260)
        col = S3 if r.nhom.startswith("3") else (S1 if r.nhom.startswith("2") else "#b5b5b5")
        parts.append(f'<text x="186" y="{y + 18}" text-anchor="end" class="tick">{esc(r.nhom)}</text>')
        parts.append(f'<path d="M194,{y + 6} h{max(bw - 4, 0):.1f} q4,0 4,4 v10 q0,4 -4,4 h-{max(bw - 4, 0):.1f} Z" fill="{col}"><title>{esc(r.nhom)}: {int(r.so_nguoi)} người ({fmt(r.pct_nguoi_hd)}%)</title></path>')
        parts.append(f'<text x="{200 + bw:.1f}" y="{y + 18}" class="lab">{int(r.so_nguoi)} người · {fmt(r.pct_nguoi_hd)}%</text>')
    h = 6 + len(d) * rowh + 4
    return f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Quy mô các nhóm">{"".join(parts)}</svg>'


# ---------------------------------------------------------------- KPI cards
n2, n3, n4, ai, ret, act = M["n2"], M["n3"], M["n4"], M["ai"], M["retention"], M["activation"]
ns_last, ns_prev = NS.iloc[-1], NS.iloc[-2]
a_deep = int(A300.get("hoi_sau", 0) + A300.get("neu_y_rieng", 0))
cards = [
    ("Người học hoạt động", f"{n2['active_window']}", f"trên {fmt(n4['accounts'], 0)} tài khoản người học thật ({fmt(100 * n2['active_window'] / n4['accounts'])}%)",
     "Có ≥1 dấu vết ở file 02/04/05/06/07/08 từ 07/10 đến 30/11, đã lọc dev, labcoach, (không ghi).", "output"),
    ("Kích hoạt trong 7 ngày", f"{fmt(act['pct_7d'])}%", f"{act['activated_7d']}/{act['mau_so']} người · nếu tính từ ngày tạo tài khoản: {fmt(M['activation_from_created']['pct'])}%",
     "Xem hết (phủ ≥80%, không tính trùng) ≥1 video trong 7 ngày kể từ hành động học đầu tiên. Mẫu số: người bắt đầu trước 24/11.", "outcome (gần)"),
    ("Quay lại tuần sau", f"{fmt(ret[0]['pct'])}%", f"{ret[0]['quay_lai']}/{ret[0]['mau_so']} người · tuần 2: {fmt(ret[1]['pct'])}% ({ret[1]['quay_lai']}/{ret[1]['mau_so']})",
     "Có hành động học (phát video >0 giây, tin tự viết, viết sổ) ở tuần kế tiếp tuần học đầu tiên. Mẫu số: người có đủ 1 tuần quan sát.", "outcome"),
    ("North Star · người xem hết ≥1 video / tuần", f"{int(ns_last.xem_het_1_video)}", f"tuần 23–29/11 · tuần trước: {int(ns_prev.xem_het_1_video)} · = {fmt(ns_last.pct_xem_het)}% người hoạt động tuần đó ({int(ns_last.hoat_dong)})",
     "Số người có ≥1 cặp người×video phủ ≥80% độ dài trong tuần (thứ Hai–Chủ nhật).", "outcome"),
    ("Dùng trợ giảng AI (tự viết)", f"{fmt(ai['pct_tu_viet'])}%", f"{ai['users_tu_viet']}/{n2['active_window']} người · tính cả tin bấm nút: {fmt(ai['pct_any'])}% · chỉ {fmt(100 * a_deep / A300.sum())}% tin ở mức đào sâu/kiến tạo",
     "Gửi ≥1 tin tự viết. KHÔNG tính tin bấm nút (slide, chọn sai, 'chưa rõ ý') và tin chép nguyên câu gợi ý. Mẫu số: người hoạt động.", "output"),
    ("Canh chừng · độ trễ AI p90", f"{fmt(M['latency']['p90'] / 1000)} s", f"trung vị {fmt(M['latency']['p50'] / 1000)} s · {M['latency']['n']} tin có đo độ trễ",
     "Phân vị 90 của do_tre_ms (file 05), người học thật, từ 07/10. Xấu đi nếu đẩy mạnh dùng AI mà không tăng tài nguyên.", "canh chừng"),
]
card_html = "".join(
    f'<div class="card"><div class="ct">{esc(t)}</div><div class="cv">{esc(v)}</div><div class="cs">{esc(s)}</div>'
    f'<div class="cd">{esc(d)}</div><div class="tag">{esc(k)}</div></div>' for t, v, s, d, k in cards)

seg_tbl = SG[["nhom", "so_nguoi", "pct_nguoi_hd", "video_cap_mo_tb", "video_pct_cap_phat_xem_het", "ai_pct_nguoi_tu_viet",
              "ai_pct_tin_la_nut", "ai_pct_nguoi_tra_loi_ban_hoc", "so_pct_nguoi_mo_so", "so_pct_nguoi_viet_y", "quay_lai_tuan_1_pct"]].copy()
seg_tbl.columns = ["Nhóm", "Số người", "% người HĐ", "Video mở / người", "% cặp đã phát xem hết", "% người tự viết cho AI*",
                   "% tin AI là nút", "% người trả lời bạn học AI*", "% người mở sổ", "% người viết sổ*", "% quay lại tuần sau"]
seg_tbl = seg_tbl.astype(object).fillna("–")
seg_rows = "".join("<tr>" + "".join(f"<td>{esc(str(v))}</td>" for v in r) + "</tr>" for r in seg_tbl.values)
seg_head = "".join(f"<th>{esc(c)}</th>" for c in seg_tbl.columns)

legend2 = (f'<div class="legend"><span><i style="background:{S1}"></i>Tự viết</span>'
           f'<span><i style="background:{S2}"></i>Bấm nút / chép gợi ý</span></div>')
legend3 = (f'<div class="legend"><span><i style="background:{S1}"></i>Mở sổ</span><span><i style="background:{S2}"></i>Viết + nhận xét</span>'
           f'<span><i style="background:{S3}"></i>Viết lại sau nhận xét</span></div>')

page = f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Preclass · Dashboard Lab 20</title>
<style>
.viz-root{{--surface-1:#ffffff;--text-primary:{TXT};--text-secondary:{TXT2};color-scheme:light}}
body{{margin:0;background:#f5f5f3;font-family:"Noto Sans","Segoe UI",Arial,sans-serif;color:var(--text-primary)}}
.wrap{{max-width:1240px;margin:0 auto;padding:24px}}
h1{{font-size:22px;margin:0 0 4px}} h2{{font-size:17px;margin:28px 0 4px}} .sub{{color:var(--text-secondary);font-size:13px;margin-bottom:12px}}
.cards{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}
.card{{background:#fff;border-radius:10px;padding:14px 16px;position:relative;border:1px solid #e8e8e8}}
.ct{{font-size:13px;color:var(--text-secondary)}} .cv{{font-size:32px;font-weight:650;margin:2px 0}}
.cs{{font-size:12.5px}} .cd{{font-size:11.5px;color:var(--text-secondary);margin-top:6px;line-height:1.35}}
.tag{{position:absolute;top:12px;right:12px;font-size:10.5px;border:1px solid #ccc;border-radius:9px;padding:1px 7px;color:var(--text-secondary)}}
.grid2{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}
.panel{{background:#fff;border-radius:10px;padding:14px 16px;border:1px solid #e8e8e8}}
.panel h3{{font-size:14px;margin:0 0 2px}} .q{{font-size:12px;color:var(--text-secondary);margin-bottom:6px}}
.note{{font-size:12px;color:var(--text-secondary);margin-top:6px;line-height:1.4}}
.tick{{font-size:11px;fill:{TXT2}}} .axl{{font-size:11px;fill:{TXT2}}} .lab{{font-size:11.5px;fill:{TXT}}}
.legend{{font-size:12px;color:var(--text-secondary);display:flex;gap:14px;margin-bottom:4px}}
.legend i{{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:5px;vertical-align:-1px}}
table{{border-collapse:collapse;font-size:12px;width:100%}} th,td{{border-bottom:1px solid #eee;padding:5px 6px;text-align:right}}
th:first-child,td:first-child{{text-align:left}} th{{color:var(--text-secondary);font-weight:600}}
details{{margin-top:6px;font-size:12px}} summary{{cursor:pointer;color:var(--text-secondary)}}
</style></head><body class="viz-root"><div class="wrap">
<h1>Preclass · Sản phẩm có giúp người học hiểu bài trước buổi lớp không?</h1>
<div class="sub">Data xuất 30/11/2026 · người học thật (bỏ <b>dev</b>, <b>labcoach-k3</b>, <b>(không ghi)</b>) · khoảng mọi file cùng ghi: 07/10–30/11 · mọi tỷ lệ ghi rõ mẫu số</div>

<h2>A. Tổng quan</h2><div class="sub">Sáu thẻ cho sếp đọc trong 30 giây</div>
<div class="cards">{card_html}</div>

<h2>B. Theo tính năng</h2>
<div class="grid2">
<div class="panel"><h3>Video · người học bỏ dở ở đâu?</h3><div class="q">Trong các cặp người×video đã phát >0 giây ({fmt(n3['pairs_played'], 0)} cặp), bao nhiêu % đã xem tới từng mốc?</div>{chart_dropoff()}
<div class="note">Rơi mạnh nhất ở 20% đầu video, rồi đi ngang. Ngoài ra {fmt(n3['pairs_zero_play'], 0)}/{fmt(n3['pairs_opened'], 0)} cặp mở mà không phát giây nào (mở rồi chuyển tab). Xem hết: {fmt(n3['cov80_opened'])}% cặp đã mở, {fmt(n3['cov80_played'])}% cặp đã phát.</div>
{table(DROP.iloc[::5].assign(pct=lambda d: (100 * d.ti_le_cap_da_xem_moc).round(1))[['phan_tram_video', 'pct', 'so_cap']].rename(columns={'phan_tram_video': '% vị trí', 'pct': '% cặp còn xem', 'so_cap': 'số cặp'}), 'đường còn xem')}</div>
<div class="panel"><h3>Video · khoá học rơi người theo ngày học</h3><div class="q">Bao nhiêu người mở video của từng ngày học (1–15)?</div>{chart_byday()}
<div class="note">Ngày 1: 489 người → ngày 8: 119 → ngày 15: 61. Rơi theo ngày học lớn hơn nhiều so với rơi trong từng video.</div>
{table(BYDAY[BYDAY.ngay_hoc <= 15].assign(xh=lambda d: (100 * d.xem_het).round(1))[['ngay_hoc', 'nguoi', 'cap', 'xh']].rename(columns={'ngay_hoc': 'ngày học', 'nguoi': 'người', 'cap': 'cặp', 'xh': '% cặp xem hết'}), 'theo ngày học')}</div>
<div class="panel"><h3>Trợ giảng AI · hỏi lúc nào, ở đoạn nào?</h3><div class="q">Mỗi chấm là một tin gửi AI (người học thật, từ 07/10, ngày học 1–15)</div>{legend2}{chart_ai_scatter()}
<div class="note">Chấm dồn ở giây 0 (hỏi "tóm tắt", chào) và ở ngày học 1–4. Tin nút (cam) rải ở giữa và cuối video, nơi có slide gợi ý và câu hỏi bật lên. Giờ gửi nhiều nhất: 22h–1h và 9h–10h.</div></div>
<div class="panel"><h3>Trợ giảng AI · người học tương tác ở mức nào?</h3><div class="q">Nhãn A (mức chủ động) trên mẫu ngẫu nhiên 300 tin, seed 20, gắn bằng Claude Opus 5.5</div>{chart_labelA()}
<div class="note">{fmt(100 * (A300.get('bam_nut', 0) + A300.get('coc_loc', 0) + A300.get('ngoai_bai', 0) + A300.get('dap_ngan', 0)) / A300.sum())}% tin ở mức 0–1 (cộc lốc, ngoài bài, bấm nút, đáp ngắn). Chỉ {fmt(100 * a_deep / A300.sum())}% là hỏi sâu / nêu ý riêng. Bạn học AI hiện {fmt(ai['classmate_lines_shown'], 0)} lượt lời, người học trả lời {ai['classmate_lines_replied']} lượt ({fmt(ai['classmate_reply_pct'])}%).</div></div>
<div class="panel"><h3>Sổ hiểu bài · từ ngày ra mắt, ai dùng, dùng tới đâu?</h3><div class="q">Số người mỗi ngày: mở sổ → viết và được Snoop nhận xét → viết lại</div>{legend3}{chart_notebook()}
<div class="note">Từ 17/11: {n4['openers']} người mở sổ ({fmt(n4['open_over_post'])}% của {n4['active_since_launch']} người hoạt động từ 17/11), {n4['writers']} người viết ({fmt(n4['write_over_post'])}%), {n4['rewriters']} người viết lại sau nhận xét. Đỉnh 27/11 (45 người mở) chưa rõ nguyên nhân.</div>
{table(NB.rename(columns={'day': 'ngày', 'mo_so': 'mở sổ', 'viet_nhan_xet': 'viết+nhận xét', 'viet_lai': 'viết lại'}), 'Sổ hiểu bài theo ngày')}</div>
<div class="panel"><h3>C. Phân nhóm · quy mô các nhóm</h3><div class="q">Chia {n2['active_window']} người hoạt động theo số ngày học thật và mức chủ động</div>{chart_segments()}
<div class="note">0 = có dấu vết nhưng không phát video, không nhắn, không viết sổ. 1 = học đúng 1 ngày. 2 = học ≥2 ngày, ít chủ động. 3 = học ≥2 ngày và (≥5 tin tự viết hoặc trả lời bạn học AI hoặc viết ≥1 ý sổ).</div></div>
</div>
<h2>C. Phân nhóm người dùng · khác nhau thế nào</h2><div class="sub">* cột dùng để định nghĩa nhóm 3, không dùng để kết luận nhóm khác nhau. Mẫu số mỗi cột: người trong nhóm (cột % cặp: cặp đã phát của nhóm).</div>
<div class="panel"><table><tr>{seg_head}</tr>{seg_rows}</table>
<div class="note">Video xem hết của nhóm chủ động (73,0%) không cao hơn nhóm học đều (78,5%): mức chủ động với AI không đi kèm xem hết nhiều hơn khi cùng mức đều đặn. 2/4 pro user đọc kỹ chỉ "nhắn nhiều" (≤8% tin ở mức đào sâu).</div></div>
</div></body></html>"""
DASH.mkdir(exist_ok=True)
(DASH / "index.html").write_text(page)
png = DASH / "dashboard.png"
subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--screenshot={png}",
                "--window-size=1280,2230", "--force-device-scale-factor=1", (DASH / "index.html").as_uri()],
               check=True, capture_output=True)
print("ghi", DASH / "index.html", png)
