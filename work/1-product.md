# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| 1. Mở app và vào màn hình Lớp học AI (`classroom`) | `02_app_sessions.csv`: `logged_in`, `session_started`, `view_opened` | `ma_hv`, `thoi_diem_vn`, `thiet_bi`, `man_hinh` | **Nói được:** người học vào app lúc nào, dùng máy tính hay điện thoại, mở màn hình nào. **Không nói được:** có thật sự học hay chỉ mở tab lên rồi bỏ đó; `logged_out` rất ít ghi nhận (75 dòng trên 1.850 lần `logged_in`) nên không đo được chính xác lúc thoát app. |
| 2. Mở và xem video bài giảng (dừng, chuyển tab, xem tới cuối) | `04_video_events.csv`: `video_opened`, `video_segments_flushed`, `video_seeked`, `video_ended` | `video`, `ngay_hoc`, `cac_doan_da_xem`, `ly_do_ghi`, `so_lan_dung`, `so_lan_chuyen_tab`, `tua_tu_giay`, `tua_den_giay` | **Nói được:** máy đã phát những đoạn giây nào, có chuyển tab hay tua không. **Dễ nói sai:** (1) nếu kéo thanh tua tới cuối video thì `video_ended` vẫn nổ dù chưa xem bài; (2) video vẫn chạy khi người học đi làm việc khác thì log vẫn ghi đoạn đã phát; (3) xem đi xem lại 1 đoạn có thể làm tổng giây phát vượt độ dài video nếu không lọc trùng đoạn. |
| 3. Trả lời câu hỏi bật lên giữa video | **Không có file ghi kết quả đúng/sai** (chỉ có dấu vết gián tiếp ở `04_video_events.csv`: `tua_qua_cau_hoi`; hoặc `05_tutor_chat.csv` nếu hỏi AI khi làm bài) | `tua_qua_cau_hoi` (file 04), `dang_lam_bai`, `lan_hoi_thu_ve_cung_cau` (file 05) | **Không nói được:** không biết người học trả lời đúng hay sai, mất bao lâu để làm câu hỏi giữa video; chỉ biết có tua vượt qua câu hỏi hay không, hoặc có bấm nút *"Vì sao mình chọn sai câu này?"* sau khi làm sai hay không. |
| 4. Nhắn hỏi trợ giảng Snoop | `05_tutor_chat.csv`: dòng tin với `kenh = video_question`, `kieu = question` | `ma_tin`, `ma_hv`, `ngay_hoc`, `vi_tri_trong_video_giay`, `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `do_tre_ms` | **Nói được:** hỏi ở giây thứ mấy, hỏi gì, AI trả lời gì. **Không nói được / dễ nói sai:** không biết người học có đọc kỹ câu trả lời hay hiểu bài hơn không; ngoài ra tin do **bấm nút gợi ý** (ví dụ bôi đen slide hoặc bấm nút hỏi lỗi sai) vẫn nằm chung bảng với tin tự gõ. |
| 5. Bạn học AI lên tiếng và mình trả lời (`@tên`) | `06_ai_classmate_messages.csv` (AI lên tiếng) và `05_tutor_chat.csv`: `kenh = video_discussion_reply`, `kieu = reply` hoặc `mention` | `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay` (file 06); `dang_tra_loi_loi_ai_ma`, `agent_duoc_goi` (file 05) | **Nói được:** bạn học AI nào xuất hiện ở giây thứ mấy và người học có nhắn lại không. **Không nói được:** nếu người học chỉ đọc lời bạn học AI rồi nghĩ trong đầu mà không gõ trả lời thì không có dấu vết phản hồi. |
| 6. Bôi đen chữ trên slide để bấm hỏi gợi ý | Chỉ ghi khi **bấm gửi** vào `05_tutor_chat.csv` (tạo câu mẫu `"giải thích giúp mình đoạn này trong bài giảng: …"`) | `cau_hoc_vien_viet`, `kieu` | **Không nói được:** việc bôi đen nhưng không bấm gửi không để lại dấu vết. **Dễ nói sai:** nếu chỉ đếm tổng số tin nhắn chat mà không tách câu mẫu này ra thì sẽ tưởng người học tự gõ câu hỏi chủ động. |
| 7. Mở Sổ hiểu bài, viết ý chính và nhờ Snoop nhận xét | `08_notebook_events.csv` (`so_hieu_bai_opened`, `so_hieu_bai_reviewed`, `so_hieu_bai_nghe_lai`, `so_hieu_bai_closed`) và `07_notebook_entries.csv` | `module`, `y_chinh`, `che_do`, `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet`, `so_giay` | **Nói được:** mở tab mấy lần, nghe lại mấy giây, nộp bản viết và sửa lại nhờ Snoop chấm mấy lần. **Không nói được:** bản viết nháp trước khi lưu (chỉ lưu bản cuối ở file 07); một số tính năng mới hơn ngày 30/11 trên web hiện tại (như chuỗi ngày học, ghi chú tự do) chưa có trong data xuất ngày 30/11. |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp):
![](./img/screenshots-1.jpg)

*(Ảnh dùng thử thêm — bạn học AI Naveen Thinking và nhận xét của Snoop trong Sổ hiểu bài):*
![](./img/screenshots-2.jpg)
![](./img/screenshots-3.jpg)

Câu trả lời đó có giúp bạn hiểu không, vì sao: **Có**, vì Snoop giải thích rõ **AI là lĩnh vực/mục tiêu chung** (máy làm việc đòi hỏi trí thông minh), còn **luật `if-else` (Rule-based)** chỉ là một cách làm cụ thể tuy còn thô nhưng vẫn nằm trong AI; đồng thời Snoop còn gắn luôn 2 mốc thời gian quay lại bài giảng (`Phần 1 · 02:02` và `02:09`) nên rất dễ đối chiếu lại kiến thức gốc. (Tương tự ở Sổ hiểu bài, Snoop chỉ rõ phần đã hiểu đúng, phần trả lời thiếu tình huống lọc thư rác và gắn nút `Nghe lại 02:20` đúng đoạn cần xem lại).

## Core Action Card (Bước 2)

**Core job của người học:** Hiểu được ý chính của bài học mới trước khi lên lớp để theo kịp bài giảng và thảo luận cùng lớp mà không bị ngợp.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| **Cả Preclass** | **Người học** · hoàn thành việc học các nội dung chính (xem video/slide, làm rõ chỗ vướng với AI và tự tóm tắt lại) · **với bài học của ngày học đó** · **xong khi** xem phủ phần lớn bài giảng và kiểm chứng được là mình nắm ý chính (qua câu hỏi hoặc tự diễn đạt lại). | Xem xong phần lớn video bài giảng kết hợp có tương tác kiểm tra hiểu bài (trả lời câu hỏi/viết ý vào Sổ hiểu bài và nhận phản hồi đạt). | Nếu chỉ tính *"mở app"* hay *"vào lớp học"* (output bề nổi), một người bấm mở rồi thoát sau 10 giây cũng được đếm là dùng, nhưng chưa hề hiểu bài. |
| **Xem video** | **Người học** · xem liền mạch các đoạn giảng trọng tâm và xử lý câu hỏi giữa bài · **với từng video bài giảng** · **xong khi** tổng thời lượng phát thực tế (không tính trùng đoạn tua lại) phủ phần lớn độ dài video và không tua bỏ qua hết bài. | `video_segments_flushed` có các đoạn đã phát không trùng nhau phủ ngưỡng hoàn thành video (ví dụ ≥80% `do_dai_giay`), không chỉ dựa vào `video_ended`. | *"Mở video"* (`video_opened`) hay chạy tới giây cuối (`video_ended`) đều là thao tác giao diện; kéo thanh tua tới cuối vẫn tạo `video_ended` dù người học chưa tiếp thu kiến thức. |
| **Trợ giảng AI** | **Người học** · tự đặt câu hỏi hoặc phản hồi làm rõ chỗ chưa hiểu, đọc và đối chiếu câu trả lời · **với trợ giảng Snoop hoặc bạn học AI** · **xong khi** giải quyết xong thắc mắc (hỏi đào sâu/nêu ý hiểu của mình hoặc áp dụng được vào câu hỏi đang làm). | Gửi tin nhắn tự viết có nội dung học tập (không tính tin bấm nút sẵn) và có bước tiếp theo chứng tỏ đã hiểu/làm tiếp bài (ví dụ hỏi sâu thêm, hoặc vượt qua câu đang làm). | *"Nhắn 1 tin cho AI"* hay *"AI đã trả lời"* chỉ là output của hộp chat; bấm nút gợi ý cho có hoặc hỏi xin đáp án ngay không đồng nghĩa với việc người học đã hiểu bài. |
| **Sổ hiểu bài** | **Người học** · tự diễn đạt lại ý chính bằng lời của mình, xem nhận xét của Snoop và sửa lại nếu còn thiếu · **với các ý chính trong Sổ hiểu bài** · **xong khi** viết xong ít nhất 1 ý chính, nhận nhận xét và hoàn thiện ý đó. | `so_hieu_bai_reviewed` (đã viết ý chính vào `07_notebook_entries.csv` và nhận phản hồi từ Snoop, đặc biệt khi `so_lan_nho_nhan_xet` ≥ 2 hoặc có ôn tập). | Chỉ bấm *"mở tab Sổ hiểu bài"* (`so_hieu_bai_opened`) mới là nhìn qua giao diện, chưa hề tự nhớ lại và diễn đạt kiến thức bằng lời của mình. |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action **học bài chuẩn bị trước buổi lớp** thường xảy ra **theo từng đợt tập trung 1–2 lần mỗi tuần (dồn vào một số ngày cố định trước lịch học)**, vì **người học sử dụng Preclass gắn với thời khóa biểu các buổi học trên lớp chứ không có nhu cầu mở app hằng ngày như mạng xã hội**. Vì vậy nhịp đo hợp là **theo tuần hoặc theo buổi học (`ngay_hoc`)**, không phải **theo ngày (DAU)**.

**Quan sát từ `02_app_sessions.csv` (và đối chiếu `04_video_events.csv`):**
- Trong `02_app_sessions.csv` (5.560 dòng từ 25/09 đến 30/11/2026 trên 611 tài khoản): xét riêng từng tuần mà người học có mở app, **trung vị (median) chỉ là 1 ngày hoạt động/tuần** (trung bình 1,75 ngày/tuần; trong tổng số 1.149 lượt tuần-tài khoản có hoạt động thì 684 lượt chỉ vào 1 ngày, 257 lượt vào 2 ngày).
- Tính trên cả giai đoạn dữ liệu, trung vị mỗi tài khoản chỉ hoạt động **2 ngày** (54,3% tài khoản chỉ xuất hiện 1–2 ngày).
- Lượng truy cập phân bố không đều theo ngày trong tuần: dồn nhiều nhất vào **Thứ Hai (1.175 dòng)**, **Thứ Sáu (988)** và **Thứ Ba (933)**, thấp nhất vào **Thứ Bảy (427)** và **Chủ Nhật (619)**. Tệp `04_video_events.csv` cũng có đúng quy luật này (Thứ Hai cao nhất với 11.509 sự kiện, Thứ Bảy 4.071 và Chủ Nhật 3.639 thấp nhất). *(Lưu ý: đây là số trên dữ liệu thô; ở Chặng 2 sẽ lọc tiếp các tài khoản test/UAT để kiểm tra lại).*

### Kiểm lại nhịp sau khi lọc tài khoản (bổ sung ở Chặng 2)

Tính lại trên **588 người học thật hoạt động 07/10–30/11** (đã bỏ `dev`, `labcoach-k3`, `(không ghi)`), chỉ đếm ngày có **hành động học** (phát video >0 giây, nhắn AI, viết sổ), không đếm ngày chỉ đăng nhập:
- Trong mỗi tuần có học, **trung vị là 1 ngày học** (trung bình 1,6); **64,7%** tuần-người chỉ có đúng 1 ngày. Kết luận "theo đợt, không hằng ngày" vẫn đúng sau khi lọc.
- Ngày học theo thứ: thứ Hai 237 · thứ Ba 182 · thứ Tư 171 · thứ Sáu 156 · thứ Năm 137 · thứ Bảy 98 · Chủ nhật 77 (lượt người×ngày).
- Giờ: hai đỉnh, **22h–1h** và **8h–10h**. Người học học đêm hoặc sáng sớm, trước giờ lớp.
- **Nội dung ngày học N được xem lần đầu vào ngày nào** (nhóm AI20K Level 3-4): ngày học 1 → 09/11, ngày học 8 → 16/11, ngày học 9 → 17/11, ngày học 10 → 18/11, ngày học 11 → 19/11, ngày học 15 → 26–27/11. **Cả lớp đi gần như mỗi ngày làm việc một ngày học**, trong khi từng người chỉ vào khoảng 1 ngày/tuần. Nghĩa là phần lớn người học **không theo kịp từng buổi**: số người mở video giảm từ 489 (ngày học 1) xuống 61 (ngày học 15).

→ Giữ **nhịp đo theo tuần** cho retention (khớp với nhịp từng người). Nhưng nội dung đi theo **buổi học**, nên tỷ lệ "học trước buổi lớp" phải đo theo từng ngày học, và cần lịch buổi lớp (data chưa có).
