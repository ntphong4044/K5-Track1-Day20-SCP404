# work/analysis · code tính số cho Lab 20

Tất cả luật nằm trong `common.py`: lọc tài khoản (N1), khoảng thời gian (N2), gộp đoạn video (N3), nhận diện tin bấm nút và tin chép câu gợi ý. Các script đọc `data/`, không ghi gì vào `data/`.

| Script | Làm gì | Ghi ra |
|---|---|---|
| `metrics.py` | Chặng 2: N1–N5, activation, retention, North Star, số cho dashboard, 10 cặp kiểm tay | `out/metrics.json`, `out/*.csv`, `out/n3_kiem_tay_10_cap_trace.txt` |
| `segments.py` | Chặng 4: phân nhóm, bảng so 3 tính năng, hồ sơ 4 pro user | `out/segments.csv`, `out/pro_users.csv`, `out/segments.json` |
| `dashboard.py` | Dựng `work/dashboard/index.html` và chụp `dashboard.png` (cần Google Chrome) | `work/dashboard/` |
| `sample_chat.py <thư_mục_tạm>` | Chặng 3: lấy mẫu 300 + 50 tin (seed 20) kèm ngữ cảnh. **Ghi file có chữ người học ra thư mục tạm ngoài repo** | (ngoài repo) |
| `build_labels.py <thư_mục_tạm>` | Gom nhãn model thành `work/3-labeling/labels.csv` (chỉ mã tin + nhãn) | `labels.csv` |
| `agreement.py [--half1]` | Độ khớp người–người, model–người, bảng nhầm lẫn; chạy sau khi điền phiếu tay | `3-labeling/agreement_auto.md`, `hand-labels.csv` |

Chạy (Python 3, pandas):
```
pip install pandas
python work/analysis/metrics.py
python work/analysis/segments.py
python work/analysis/dashboard.py
```
Thư mục `out/` chỉ chứa bảng đã tổng hợp và mã giả (`ma_hv`, `ma_tin`), không có chữ người học.
