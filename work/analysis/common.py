"""Hàm dùng chung cho Lab 20 · Preclass.

Mọi luật (lọc tài khoản, người hoạt động, xem hết, tin bấm nút...) nằm ở đây
để các script sau dùng cùng một định nghĩa. Không ghi gì vào data/.
"""
from pathlib import Path
import re
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
OUT = Path(__file__).resolve().parent / "out"
OUT.mkdir(exist_ok=True)

# ---- Mốc thời gian -------------------------------------------------------
WINDOW_START = pd.Timestamp("2026-10-07")   # ngày cuối cùng trong 4 file 02/04/05/06 bắt đầu ghi (06 từ 07/10)
DATA_END = pd.Timestamp("2026-11-30 23:59:59")
NOTEBOOK_LAUNCH = pd.Timestamp("2026-11-17")

# ---- N1 · Lọc tài khoản ---------------------------------------------------
TEST_GROUPS = {"dev", "labcoach-k3"}          # tài khoản đội phát triển + coach
UNLABELED = "(không ghi)"                    # tạo lẻ ngoài danh sách lớp
COMPLETE_THRESHOLD = 0.80                    # N3: phủ ≥80% độ dài video (không tính trùng)


def read(name, **kw):
    return pd.read_csv(DATA / name, encoding="utf-8-sig", **kw)


def load():
    L = read("01_learners.csv", dtype=str)
    L["nhom_lop"] = L["nhom_lop"].fillna(UNLABELED)
    S = read("02_app_sessions.csv")
    V = read("03_videos.csv")
    E = read("04_video_events.csv")
    C = read("05_tutor_chat.csv", dtype={"ma_tin": str, "ma_hv": str})
    A = read("06_ai_classmate_messages.csv")
    NE = read("07_notebook_entries.csv")
    NV = read("08_notebook_events.csv")
    for df, col in [(S, "thoi_diem_vn"), (E, "thoi_diem_vn"), (C, "thoi_diem_vn"),
                    (A, "thoi_diem_vn"), (NV, "thoi_diem_vn"), (NE, "tao_luc_vn")]:
        df["ts"] = pd.to_datetime(df[col])
        df["day"] = df["ts"].dt.normalize()
    C["tpl"] = chat_template(C["cau_hoc_vien_viet"])
    return dict(L=L, S=S, V=V, E=E, C=C, A=A, NE=NE, NV=NV)


def real_ids(L, drop_unlabeled=True):
    """Tài khoản người học thật (phương án chọn ở N1)."""
    bad = set(TEST_GROUPS)
    if drop_unlabeled:
        bad.add(UNLABELED)
    return set(L.loc[~L["nhom_lop"].isin(bad), "ma_hv"])


# ---- Tin do app tự điền khi bấm nút --------------------------------------
SLIDE_TPL = re.compile(r"^\s*giải thích giúp mình đoạn này trong bài giảng", re.I)
WRONG_TPL = re.compile(r"^\s*vì sao mình chọn sai câu này", re.I)
# Mẫu thứ ba, không có trong mô tả data: 'Mình chưa rõ ý "<ý chính>":' (6 tin, từ 17/11 = ngày Sổ hiểu bài ra mắt)
NOTE_TPL = re.compile(r'^\s*mình chưa rõ ý\s*["“]', re.I)


def chat_template(text):
    t = text.fillna("")
    out = pd.Series("tu_viet", index=text.index)
    out[t.str.match(SLIDE_TPL)] = "nut_slide"
    out[t.str.match(WRONG_TPL)] = "nut_chon_sai"
    out[t.str.match(NOTE_TPL)] = "nut_chua_ro_y"
    # Luật 10 bộ nhãn A: chép nguyên câu gợi ý trên slide (câu gợi ý lấy từ chính
    # các tin bấm nút slide trong data) → coi như bấm nút, tách riêng 'chep_goi_y'.
    sug = (t[out == "nut_slide"].str.extract(r'bài giảng:\s*["“](.+?)["”]\s*$', expand=False)
           .dropna().str.strip().str.lower())
    norm = t.str.strip().str.strip('"').str.lower()
    out[(out == "tu_viet") & norm.isin(set(sug))] = "chep_goi_y"
    return out


def is_self_written(tpl):
    return tpl == "tu_viet"


# ---- Video: hợp các đoạn đã phát ------------------------------------------
def parse_segments(s):
    if not isinstance(s, str) or not s.strip():
        return []
    segs = []
    for part in s.split(";"):
        part = part.strip()
        if "-" not in part:
            continue
        a, b = part.split("-", 1)
        try:
            a, b = float(a), float(b)
        except ValueError:
            continue
        if b > a:
            segs.append((a, b))
    return segs


def merge(segs):
    segs = sorted(segs)
    out = []
    for a, b in segs:
        if out and a <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def pair_table(E, V):
    """Một dòng = một cặp người × video, với các cách đo 'xem hết'."""
    dur = V.set_index("video")["do_dai_giay"]
    E = E.copy()
    E["segs"] = E["cac_doan_da_xem"].map(parse_segments)
    rows = []
    for (hv, vid), g in E.groupby(["ma_hv", "video"], sort=False):
        segs = [s for lst in g["segs"] for s in lst]
        d = dur.get(vid)
        raw = sum(b - a for a, b in segs)
        if pd.notna(d):
            clipped = [(max(0, a), min(d, b)) for a, b in segs if min(d, b) > max(0, a)]
            m = merge(clipped)
            uniq = sum(b - a for a, b in m)
        else:
            m, uniq = merge(segs), None
        ev = g["su_kien"]
        seeks = g[ev == "video_seeked"]
        seek_end = bool(pd.notna(d) and (seeks["tua_den_giay"] >= 0.95 * d).any()) if len(seeks) else False
        rows.append(dict(
            ma_hv=hv, video=vid, ngay_hoc=g["ngay_hoc"].iloc[0], dur=d,
            n_open=int((ev == "video_opened").sum()),
            has_ended=bool((ev == "video_ended").any()),
            raw_sec=raw, uniq_sec=uniq,
            raw_ratio=raw / d if pd.notna(d) else None,
            coverage=uniq / d if pd.notna(d) else None,
            seek_to_end=seek_end,
            skip_quiz=bool((g["tua_qua_cau_hoi"] == 1).any()),
            first_ts=g["ts"].min(), first_day=g["day"].min(),
            merged=m,
        ))
    P = pd.DataFrame(rows)
    P["complete"] = P["coverage"] >= COMPLETE_THRESHOLD
    return P
