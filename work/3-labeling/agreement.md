# Độ khớp (Chặng 3)

> **Trạng thái: model v1 đã gắn xong cả 30 tin của phiếu (`labels.csv`, `pham_vi = phieu30`, `phien_ban = v1`). Đang chờ nhãn tay của hai người.** Phần gắn tay bắt buộc làm **không dùng AI**, nên các ô số khớp dưới đây để trống cho tới khi hai người điền xong `data/hand_label_sheet.csv`. Sau đó chạy:
> ```
> python work/analysis/agreement.py --half1   # chỉ xem lỗi model v1 ở stt 1–15 → sửa prompt (prompt.md)
> python work/analysis/agreement.py           # tính đủ bảng, ghi agreement_auto.md, chép nhãn sang hand-labels.csv
> ```
> rồi chép số từ `agreement_auto.md` vào các bảng dưới.

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | | |
| Model (prompt v1) với nhãn chốt | | |
| Model (prompt v2) với nhãn chốt (đo trên nửa sau 16–30) | /15 | |

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | | | | | | | |
| ngoai_bai | | | | | | | |
| bam_nut | | | | | | | |
| dap_ngan | | | | | | | |
| tu_hoi | | | | | | | |
| hoi_sau | | | | | | | |
| neu_y_rieng | | | | | | | |

**Nhãn model v1 trên 30 tin của phiếu** (để đối chiếu khi chốt): tu_hoi 9 · bam_nut 8 · hoi_sau 4 · ngoai_bai 3 · dap_ngan 3 · neu_y_rieng 2 · coc_loc 1. Chi tiết theo mã tin: `labels.csv`.

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| | | | |

*(Điền sau khi có nhãn chốt. Ứng viên đã thấy khi model gắn, xem cuối `prompt.md`: T00399, T01432, T01097.)*

## Phân bố nhãn trên toàn bộ (hoặc mẫu)

**Mẫu 300 tin** (ngẫu nhiên, seed 20, người học thật), nhãn của model v1:

| Nhãn A | Số tin | % |
|---|---:|---:|
| `bam_nut` | 95 | 31,7% |
| `tu_hoi` | 91 | 30,3% |
| `dap_ngan` | 30 | 10,0% |
| `hoi_sau` | 30 | 10,0% |
| `ngoai_bai` | 25 | 8,3% |
| `coc_loc` | 21 | 7,0% |
| `neu_y_rieng` | 8 | 2,7% |

Theo mức: **mức 0** (cộc lốc, ngoài bài) 15,3% · **mức 1** (bấm nút, đáp ngắn) 41,7% · **mức 2** (tự hỏi) 30,3% · **mức 3–4** (hỏi sâu, nêu ý riêng) **12,7%**.

Trong 95 tin `bam_nut`: 72 tin khớp mẫu nút trong code (61 bôi đen slide, 10 chọn sai, 1 "Mình chưa rõ ý"), 21 tin chép nguyên câu gợi ý slide (luật 10), 2 tin model tự nhận là chép văn bản có sẵn.

**Nhãn B trên mẫu 300:** `khai_niem` 47,7% · `khong_hoc` 14,0% · `trao_doi_y` 11,3% · `lam_bai` 10,7% · `dinh_huong` 9,0% · `app_lop` 2,7% · `ap_dung` 2,3% · `giai_thich_lai` 2,3%.

**Quay lại ba giả thuyết Chặng 2:** H3 kiểm được: 57,0% tin ở mức 0–1, chỉ 12,7% ở mức 3–4. **Độ tin cậy của con số này phụ thuộc vào độ khớp model–người ở bảng trên**: nếu model khớp kém ở `hoi_sau`/`neu_y_rieng`, con số 12,7% phải ghi kèm khoảng sai.

**Thẻ "dùng trợ giảng AI" trên dashboard:** **không** tính `bam_nut` (gồm cả tin chép câu gợi ý) là "dùng". Tin cộc lốc **vẫn** tính, vì người học đã tự gõ, nhưng thẻ ghi kèm tỷ lệ tin ở mức sâu (12,7%) để không đọc nhầm "dùng" thành "dùng có ích".
