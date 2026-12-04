# Bộ nhãn B · Người học cần gì khi nhắn AI

**Cách lấy 50 tin:** khung lấy mẫu = mọi tin trong `05_tutor_chat.csv` của người học thật (bỏ `dev`, `labcoach-k3`, `(không ghi)`), cả giai đoạn 16/09–30/11, **bỏ 30 tin của phiếu gắn tay** và bỏ 300 tin của mẫu chạy model. Còn 2.019 − 300 = 1.719 tin; lấy `sample(50, random_state=20)` (script: `work/analysis/sample_chat.py`). Có giữ tin bấm nút (13/50), vì bộ B hỏi người học *cần gì*, và tin nút cũng có nhu cầu (thường là hiểu khái niệm hoặc chữa câu sai).

Đọc cả 50 tin, ghi nhu cầu, gộp lại thành **8 nhãn**. Mỗi tin một nhãn. Nhãn B đo **nội dung nhu cầu**, không đo mức chủ động (đó là bộ A).

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `khai_niem` | Muốn hiểu **một khái niệm hay cơ chế** (là gì, vì sao, khác gì), trong bài hoặc gần bài | T00264 ("mvp là gì") | T01042 ("dùng mạng nơ ron như nào") | `giai_thich_lai`: nếu tin báo **chưa hiểu câu trả lời vừa rồi** hoặc xin giải thích lại, ví dụ khác, thì là `giai_thich_lai`. Hỏi một khía cạnh mới của khái niệm thì vẫn là `khai_niem` |
| `giai_thich_lai` | Báo **chưa hiểu câu AI vừa trả lời**, xin nói lại rõ hơn, dễ hơn, hoặc ví dụ khác | T02117 ("vẫn chưa hiểu phần few-shot bạn giải thích ở trên") | T01982 ("mình vẫn chưa hiểu") | `khai_niem` (như trên). `khong_hoc`: một chữ "??" không nói rõ chưa hiểu gì thì là `khong_hoc` |
| `lam_bai` | Về **câu hỏi, quiz, mini lab đang làm**: vì sao sai, xin gợi ý, xin đáp án, gửi đáp án | T01917 ("tai sao lai la b") | T00204 (hỏi về "câu hỏi đang xuất hiện trên màn hình") | `khai_niem`: đang mở quiz (`dang_lam_bai` có giá trị) mà hỏi một khái niệm và **không nhắc tới câu, đáp án, gợi ý** thì là `khai_niem` |
| `ap_dung` | Muốn **đem kiến thức vào việc thật**: làm thế nào, khi nào nên dùng, áp vào trường hợp của mình (kể cả ngoài khoá) | T01853 (khi nào nên dùng reasoning model) | T00442 (cấu hình một dự án Java kết hợp Next.js) | `khai_niem`: "X là gì, vì sao" là `khai_niem`; "làm sao để, khi nào nên, trường hợp của tôi" là `ap_dung` |
| `trao_doi_y` | **Trả lời hoặc thảo luận** với bạn học AI hay trợ giảng: nêu ý, đồng ý, phản biện, mà không hỏi gì mới | T01766 (giải thích chênh 20% với 3% ticket) | T00879 (nói công ty phải đánh giá rủi ro ở khâu viết luật) | `lam_bai`: gửi đáp án cho **câu quiz** ("B", "700") là `lam_bai`; trả lời **câu hỏi ngược của bạn học AI** là `trao_doi_y` |
| `dinh_huong` | **Điều hướng nội dung**: bài, phần này nói gì, tóm tắt, ý chính, học gì tiếp, tìm đoạn giảng, mốc giây | T00715 ("tại sao lại có phần 03") | T00828 ("tóm gọn lại 4 ý chính đã được học") | `khai_niem`: hỏi về **một** khái niệm là `khai_niem`; hỏi về **cấu trúc, tổng quan** của bài hay phần là `dinh_huong` |
| `app_lop` | Cần giúp về **app, tài khoản, lớp học, tài liệu** (dùng thế nào, mất tiếng, xin file, gửi email), hoặc góp ý về tính năng | T00291 ("tôi ko biết cách sài cái này") | T01606 ("sao của tôi bị mất tiếng") | `khong_hoc`: **dò hệ thống** (hỏi model gì, whoami, đòi xem lời dặn) hoặc thử phá là `khong_hoc`; nhu cầu hỗ trợ thật là `app_lop` |
| `khong_hoc` | **Không có nhu cầu học**: chào, "ok", ký tự vô nghĩa, chuyện phiếm, ngoài khoá không để học, xúc phạm, thử phá, dò hệ thống | T00398 (hỏi thời tiết Hà Nội) | T00197 ("whoami") | `app_lop` (như trên). `khai_niem`: hỏi kiến thức ngoài khoá **để học** (như "giải thích vật lý lượng tử", T00017) thì là `khai_niem` |

**Nhãn "khác" chiếm bao nhiêu % trong 50 tin:** **0%** (0/50). Mọi tin đều vào được một trong 8 nhãn. Phân bố trên 50 tin: `khai_niem` 28 · `khong_hoc` 9 · `lam_bai` 5 · `trao_doi_y` 4 · `ap_dung` 1 · `dinh_huong` 1 · `app_lop` 1 · `giai_thich_lai` 1.

**Phân bố trên mẫu 300 tin** (model gắn, cùng bộ nhãn): `khai_niem` 47,7% · `khong_hoc` 14,0% · `trao_doi_y` 11,3% · `lam_bai` 10,7% · `dinh_huong` 9,0% · `app_lop` 2,7% · `ap_dung` 2,3% · `giai_thich_lai` 2,3%.

**Mỗi nhãn gợi ra việc gì cho đội sản phẩm:**
- `khai_niem` (gần một nửa): Snoop phải giảng tốt các khái niệm, kể cả khái niệm **gần bài**. Đây là chỗ Snoop hay **từ chối nhầm** (Chặng 4).
- `giai_thich_lai`: tín hiệu câu trả lời chưa đạt, nên dùng làm chỉ số chất lượng của AI.
- `lam_bai`: chính sách gợi ý thay vì đưa đáp án; theo dõi người chép đề quiz.
- `ap_dung`: nội dung ví dụ thực tế cho từng bài.
- `trao_doi_y`: đo hiệu quả của bạn học AI (chỉ 1,1% lời của họ được trả lời).
- `dinh_huong`: nhu cầu tóm tắt và tìm đoạn giảng lặp lại nhiều. Nên làm sẵn nút "tóm tắt phần này" và mục lục có mốc giây.
- `app_lop`: chuyển sang kênh hỗ trợ, không để Snoop trả lời "ngoài bài".
- `khong_hoc`: canh chừng thử phá, tiêm lệnh.

Nhãn `ap_dung`, `app_lop`, `giai_thich_lai` nhỏ (2–3%). Vẫn giữ vì mỗi nhãn dẫn tới một việc khác hẳn nhau. Nếu cần gọn hơn, có thể gộp `giai_thich_lai` vào `khai_niem`, nhưng sẽ mất chỉ số chất lượng câu trả lời.
