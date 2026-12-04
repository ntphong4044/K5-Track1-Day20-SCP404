"""Chặng 3 · lấy mẫu tin để gắn nhãn (seed 20). Ghi file có chữ ra NGOÀI repo (thư mục tạm)."""
import sys
import pandas as pd
from common import *

dest = sys.argv[1]
D = load(); L, C = D["L"], D["C"]
R = real_ids(L)
C = C.sort_values(["ma_hv", "ts"]).copy()
# tin trước của cùng người, cùng video, cách ≤45 phút (giống phiếu gắn tay)
C["prev_text"] = C.groupby(["ma_hv", "video"]).cau_hoc_vien_viet.shift()
C["prev_ts"] = C.groupby(["ma_hv", "video"]).ts.shift()
C.loc[(C.ts - C.prev_ts) > pd.Timedelta(minutes=45), "prev_text"] = None
C["prev_ai"] = C.groupby(["ma_hv", "video"]).cau_ai_tra_loi.shift()
C.loc[C.prev_text.isna(), "prev_ai"] = None
hand = set(read("hand_label_sheet.csv", dtype=str).ma_tin)
frame = C[C.ma_hv.isin(R) & ~C.ma_tin.isin(hand)]
cols = ["ma_tin", "ma_hv", "ngay_hoc", "kieu", "agent_duoc_goi", "dang_lam_bai", "tpl",
        "loi_ai_dang_duoc_tra_loi", "prev_text", "prev_ai", "cau_hoc_vien_viet"]
s300 = frame.sample(300, random_state=20)
s50 = frame.drop(s300.index).sample(50, random_state=20)
s300[cols].to_csv(f"{dest}/sample300.csv", index=False)
s50[cols].to_csv(f"{dest}/sample50.csv", index=False)
C[C.ma_tin.isin(hand)][cols].to_csv(f"{dest}/hand30_ctx.csv", index=False)
C[C.ma_hv.isin(R)][cols + ["ts", "video", "vi_tri_trong_video_giay", "cau_ai_tra_loi"]].to_pickle(f"{dest}/chat_real.pkl")
print("frame", len(frame), "| 300:", s300.tpl.value_counts().to_dict(), "| 50:", s50.tpl.value_counts().to_dict())
