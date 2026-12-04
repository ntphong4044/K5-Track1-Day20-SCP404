# Độ khớp (Chặng 3)

> Nhãn tay: hai người gắn riêng, không dùng AI, trên `data/hand_label_sheet.csv`; ba cột nhãn chép sang `hand-labels.csv`. Nhãn model: `labels.csv` (`pham_vi = phieu30`, `phien_ban = v1`/`v2`). Số dưới đây do `python work/analysis/agreement.py` tính (bản đầy đủ: `agreement_auto.md`).

| So sánh | Khớp / 30 | % | Kappa |
|---|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 26/30 | 86,7% | 0,84 |
| Model (prompt v1) với nhãn chốt | 24/30 | 80,0% | 0,75 |
| · v1, nửa đầu 1–15 (dùng để sửa prompt) | 13/15 | 86,7% | |
| · v1, nửa sau 16–30 | 11/15 | 73,3% | |
| **Model (prompt v2) với nhãn chốt, đo trên nửa sau 16–30** | **11/15** | **73,3%** | 0,63 |
| Model v2 cả 30 (tham khảo; nửa đầu đã dùng để sửa nên số đẹp giả) | 26/30 | 86,7% | |

**Đọc kết quả:**
- **Model khớp với nhóm (80,0%) thấp hơn mức hai người khớp nhau (86,7%).** Nghĩa là model chưa thay được một người gắn nhãn; độ lệch không chỉ do bộ nhãn mơ hồ.
- **Sửa prompt: trên nửa sau, như cũ (11/15 → 11/15).** Hai luật sửa ở v2 chữa đúng hai lỗi của nửa đầu, nhưng không có tin nào ở nửa sau rơi vào hai trường hợp đó. Lỗi ở nửa sau thuộc kiểu khác (bên dưới). Số 86,7% của v2 trên cả 30 là "đẹp giả", vì nửa đầu đã được nhìn khi sửa.
- **Hai người lệch nhau ở 4 tin, đều ở ranh giới `hoi_sau`/`tu_hoi`/`coc_loc`** (stt 2, 5, 13, 20). Model cũng sai nhiều nhất ở đúng ranh giới này. Luật cần viết rõ hơn là luật 3 (thế nào là "nối với lượt trước") và luật 6 (tin cực ngắn nhưng có nội dung như "phần pdf").

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | **1** | 0 | 0 | 0 | 0 | 0 | 0 |
| ngoai_bai | 0 | **3** | 0 | 0 | 0 | 0 | 0 |
| bam_nut | 0 | 0 | **5** | 0 | 1 | 0 | 0 |
| dap_ngan | 0 | 0 | 0 | **3** | 0 | 0 | 0 |
| tu_hoi | 0 | 0 | 3 | 0 | **6** | 0 | 0 |
| hoi_sau | 0 | 0 | 0 | 0 | 2 | **4** | 0 |
| neu_y_rieng | 0 | 0 | 0 | 0 | 0 | 0 | **2** |

Theo từng nhãn (v1): `coc_loc` 1/1 · `ngoai_bai` 3/3 · `dap_ngan` 3/3 · `neu_y_rieng` 2/2 · `bam_nut` 5/6 · `hoi_sau` 4/6 · **`tu_hoi` 6/9**. Nhãn dễ (`ngoai_bai`, các câu mẫu nút) khớp hết; nhãn khó là `tu_hoi` và `hoi_sau`. Model không bao giờ nhầm sang mức sâu hơn (`neu_y_rieng`), mà nhầm giữa mức 1, 2, 3.

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| T00399 | `hoi_sau` | `tu_hoi` (v1) → `hoi_sau` (v2) | **Định nghĩa mơ hồ.** Luật 3 nói "cùng ý"; model hiểu là đúng một khái niệm, trong khi tin có từ nối "thế" và hỏi trình tự của chính các phần prompt vừa giảng. Đã sửa ở v2 |
| T00852 | `bam_nut` | `tu_hoi` (v1) → `bam_nut` (v2) | **Thiếu ngữ cảnh.** Cụm "mục tiêu bài học" là tiêu đề trên slide (nhóm thấy khi dùng app), nhưng data không có chữ trên slide; model chỉ thấy một câu hỏi lặp lại nên áp luật "hỏi lại y câu cũ = tu_hoi". Đã sửa ở v2 |
| T01301 | `hoi_sau` | `tu_hoi` (v1 và v2) | **Thiếu tín hiệu nối.** Tin là cụm "phần pdf", đáp lại câu AI hỏi "bạn muốn rõ chỗ nào" sau tin "giải thích bài học". Không có từ nối nên model không coi là nối lượt trước. Hai người cũng lệch nhau ở tin này (`coc_loc` và `hoi_sau`). Nếu sửa tiếp thì luật 3 cần thêm: "trả lời câu hỏi làm rõ của AI để thu hẹp yêu cầu trước" là nối lượt trước |

**Một lỗi có hệ thống, cần ghi riêng:** T01544, T01075, T01068 (stt 24–26) được nhóm chốt `tu_hoi`, nhưng model gắn `bam_nut`. Ba tin này **trùng nguyên văn câu gợi ý trên slide**: chính câu đó nằm trong các tin bấm nút bôi đen slide ở file 05, nên code tiền xử lý xếp chúng vào luật 10 trước khi đưa model. Đây không phải model bị lái, mà là **hai cách hiểu luật 10**. Nhóm hiểu là chỉ coi là chép khi có bằng chứng người học không tự gõ; data thì không phân biệt được gõ tay hay dán (luật 10 tự nêu điều này). Nhóm giữ `tu_hoi`. Hệ quả cho các số trên mẫu 300 nêu ở phần dưới.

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

**Quay lại ba giả thuyết Chặng 2:** H3 kiểm được: 57,0% tin ở mức 0–1, chỉ 12,7% ở mức 3–4. Độ tin cậy:
- Model khớp nhãn chốt 80%. Ở mức sâu, model gắn đúng 4/6 `hoi_sau` và 2/2 `neu_y_rieng`, và **không bao giờ đẩy tin lên mức sâu hơn nhãn chốt**. Vì vậy 12,7% nhiều khả năng là **cận dưới**: có thể vài tin `hoi_sau` bị gắn thành `tu_hoi`.
- Nếu theo cách nhóm hiểu luật 10 (tin trùng câu gợi ý vẫn là `tu_hoi`), 21 tin chép gợi ý trong mẫu 300 chuyển sang `tu_hoi`: `bam_nut` 31,7% → 24,7%, mức 0–1 57,0% → **50,0%**, mức 3–4 vẫn 12,7%. **Kết luận H3 (phần lớn tin ở mức thấp, mức sâu là thiểu số) không đổi.**

**Thẻ "dùng trợ giảng AI" trên dashboard:** **không** tính `bam_nut` là "dùng". Thẻ hiện cũng loại tin trùng câu gợi ý (27,9%, 164/588); nếu tính chúng là tự viết theo cách hiểu của nhóm ở luật 10 thì là 28,6% (168/588), chênh 0,7 điểm. Tin cộc lốc **vẫn** tính, vì người học đã tự gõ, nhưng thẻ ghi kèm tỷ lệ tin ở mức sâu (12,7%) để không đọc nhầm "dùng" thành "dùng có ích".
