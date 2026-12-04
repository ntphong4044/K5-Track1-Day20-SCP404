# Chặng 4 · Phân nhóm, pro user, trả lời sếp

> Số tính bằng [`analysis/segments.py`](analysis/segments.py) (bảng: `analysis/out/segments.csv`, `analysis/out/pro_users.csv`). Cùng quy ước Chặng 2: người học thật (bỏ `dev`, `labcoach-k3`, `(không ghi)`), khoảng 07/10–30/11, 588 người hoạt động. Trích dẫn dưới 20 chữ, dẫn bằng mã tin.

## Định nghĩa nhóm

Hai trục, đều là số đếm hành vi, không cần nhãn:
- **Độ đều đặn:** số ngày khác nhau có hành động học (phát video >0 giây, gửi tin cho AI, viết hoặc nghe lại trong sổ).
- **Mức chủ động:** số tin **tự viết** cho AI (không tính tin bấm nút, tin chép câu gợi ý), số lần **trả lời bạn học AI**, số ý viết trong **Sổ hiểu bài**.

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---:|---:|
| 0 · Mở app, chưa học | Có dấu vết (đăng nhập, mở màn, mở video) nhưng **0 ngày** có hành động học | 147 | 25,0% |
| 1 · Ghé qua | Hành động học đúng **1 ngày** | 209 | 35,5% |
| 2 · Học đều | Hành động học **≥2 ngày**, nhưng không đạt điều kiện chủ động | 163 | 27,7% |
| 3 · Học chủ động (pro user) | Hành động học **≥2 ngày** **và** (≥5 tin tự viết cho AI **hoặc** ≥1 lần trả lời bạn học AI **hoặc** ≥1 ý trong Sổ hiểu bài) | 69 | 11,7% |

Ngưỡng 5 tin tự viết ≈ phân vị 90 của số tin tự viết trên người hoạt động (trung vị là 0). Nhóm 1 có 17 người đạt điều kiện chủ động nhưng chỉ học 1 ngày; chúng tôi xếp họ vào "Ghé qua", vì pro user phải quay lại.

**Đã kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ:** 69 người thuộc `AI20K Level 3-4` (65), `3A` (2), `3B` (2). Không ai thuộc `dev`, `labcoach-k3`, `(không ghi)`, vì đã lọc từ đầu. Kiểm ngược: nếu **không** lọc, tài khoản `dev` HV11B9E8 (81 tin) và HV3A97C8 (53 tin) sẽ đứng đầu danh sách nhắn nhiều và lọt vào nhóm 3. Kiểm thêm "nhiều vì bấm nút": nhóm 3 có 26,4% tin là tin nút, nhưng điều kiện vào nhóm chỉ đếm tin tự viết. Kiểm "nhiều vì để video chạy": điều kiện vào nhóm không dựa vào thời lượng video.

## So sánh ba tính năng giữa các nhóm

Cột có dấu * là cột dùng để định nghĩa nhóm 3: chỉ để mô tả, **không** dùng để kết luận nhóm 3 khác nhóm khác (tránh vòng lặp).

| Nhóm | Video: video mở / người · % cặp đã phát xem hết · trung vị video xem hết | Trợ giảng AI: % người tự viết* · tin tự viết TB* · % tin là nút · % người trả lời bạn học AI* | Sổ hiểu bài: % người mở sổ · % người viết ý* | Quay lại tuần sau (mẫu số) |
|---|---|---|---|---|
| 0 · Mở app, chưa học | 2,8 · – (không phát) · 0 | 0% · 0 · – · 0% | 6,1% · 0% | – |
| 1 · Ghé qua | 4,6 · 30,9% · 0 | 25,8% · 1,0 · 19,8% · 1,4% | 16,7% · 4,3% | 0% (157) |
| 2 · Học đều | 14,6 · **78,5%** · 3 | 28,8% · 0,6 · **79,7%** · 0% | 22,7% · 0% | 55,2% (154) |
| 3 · Học chủ động | 17,2 · **73,0%** · 5 | 91,3% · 9,8 · 26,4% · 53,6% | 46,4% · 23,2% | 68,2% (66) |

Đọc bảng:
- **Video:** nhóm 2 và 3 đều xem hết phần lớn video đã phát (78,5% và 73,0%). Nhóm chủ động **không** xem hết nhiều hơn nhóm học đều. Khác biệt lớn nằm giữa nhóm 1 và nhóm 2–3.
- **Trợ giảng AI:** nhóm học đều *có* dùng AI (28,8% người có tự viết), nhưng **79,7% tin của họ là bấm nút**. Nhóm chủ động thì ngược lại: phần lớn tin là tự viết.
- **Sổ hiểu bài:** mở sổ (không dùng để chia nhóm) cao nhất ở nhóm 3 (46,4%), nhưng ngay cả nhóm 2 cũng có 22,7% người đã mở mà không viết.
- **Quay lại tuần sau:** nhóm 3 cao hơn nhóm 2 (68,2% so với 55,2%). Lưu ý cột này liên quan tới điều kiện "≥2 ngày học" của cả hai nhóm, nên chỉ so được nhóm 2 với nhóm 3, không so với nhóm 1.
- Nhóm 0 (147 người, 25%) là nhóm lớn bị bỏ qua: vào app, mở trung bình 2,8 video nhưng **không phát giây nào**.

## Chân dung 4 pro user (mỗi người đọc 2)

Chọn 4 người trong nhóm 3, đa dạng về kiểu dùng: nhiều tin tự viết nhất (HV2F457E), dùng Sổ hiểu bài nhiều nhất (HVFE6ABE), học qua 4 tuần với nhiều tin (HV949369), đều đặn nhất (HV34D7BF, 14 ngày học, 5 tuần). Cả 4 thuộc `AI20K Level 3-4`. **Mọi tin của 4 người (158 tin) đã gắn nhãn A** (`3-labeling/labels.csv`, `pham_vi = pro_user`).

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| **HV2F457E** | 6 ngày học trong 2 tuần (10/11–28/11), hay vào lúc 19h, 22h, 14h. Mở 17 video, **xem hết 4** | Phần lớn hỏi ở giây 0 của video. Hỏi định nghĩa (API, MCP, LLM), xin tóm tắt, xin file bài giảng và slide qua email; hỏi lặp một câu 3 lần (T01382–T01384; T01385, T01389, T01391) | 49 tin: cộc lốc 7 · ngoài bài 7 · bấm nút 1 · đáp ngắn 1 · tự hỏi 29 · hỏi sâu 3 · nêu ý 1 → **8,2% sâu** | **Chỉ nhắn nhiều.** Nhiều tin dò hệ thống hoặc đưa thông tin cá nhân: đưa số điện thoại (T01334), đòi "gửi mã API" (T01381), hỏi "call model gì" (T02133) | Để **lấy tài liệu, tóm tắt**. Có một chuỗi hiểu thật: "giải thích dễ hiểu đời sống" (T00987) | **2/5 đạt.** T00987 đạt (ví dụ quầy giao dịch rõ). T00991 sai: hỏi "MCP là gì" mà AI đáp "Bạn chọn B là đúng rồi", nhầm sang câu quiz. T00992 đạt (sửa lại đúng ý). T01381 sai: trả câu lạc, không từ chối rõ. T02133 sai: không trả lời câu hỏi, nói lại về chatbot | Người 1 |
| **HVFE6ABE** | 13 ngày học trong 3 tuần (09/11–25/11), hay vào 8h, 22h, 23h. Mở 57 video, **xem hết 53**. **19 ý** trong Sổ hiểu bài, mở sổ 17 lần | Hỏi đúng chỗ đang xem: lý thuyết vấn đề (ngày 2), RAG, chunking (ngày 7), agent (ngày 8). Sau mỗi lần chọn sai đều bấm "Vì sao mình chọn sai" (11 lần) rồi hỏi tiếp | 51 tin: bấm nút 30 · đáp ngắn 1 · tự hỏi 9 · hỏi sâu 7 · nêu ý 4 → **21,6% sâu** | **Sâu thật.** Đem ví dụ của chính mình: kể đã nhờ agent "push file lên github" (T00972), kể đã thử prompt (T00904). Tự so sánh: "ví agent card giống như thẻ sinh viên?" (T01681), so với tin nhắn giữa người với người (T01491) | Để **hiểu**. Dùng nút nhiều nhưng hỏi tiếp sau nút: T01706 (nút) → T01707 hỏi cách tính confusion matrix | **2/5 đạt.** T00831 đạt. T00833 **từ chối nhầm**: xin ví dụ chi phí chìm (khái niệm trong bài), AI bảo "chưa có căn cứ". T01433 đạt (giảng R-A-G rõ). T01707 lạc: hỏi cách tính, AI chỉ lặp lại đáp án quiz. T00972: bạn học AI đáp vô nghĩa, lặp lời chào của video | Người 1 |
| **HV949369** | 7 ngày học trong 4 tuần (08/11–26/11), **học đêm** (0h, 22h, 23h). Mở 25 video, **xem hết 23** | Ngày 1 hỏi dày theo từng mốc video (giới hạn 1, 2, 3: T00677, T00678, T00680). Về sau chủ yếu "tóm tắt phần này" (10 tin, ví dụ T01168, T01906) | 36 tin: bấm nút 7 · đáp ngắn 3 · tự hỏi 17 · hỏi sâu 3 · nêu ý 6 → **25,0% sâu** | **Sâu thật** ở ngày đầu: tự tóm lại bằng lời mình rồi hỏi "đúng ko ạ" (T00660, T00662), tự đặt ví dụ temperature (T00669), trả lời bạn học AI có lý do (T00676, T00694). Về sau học nhanh bằng tóm tắt | Để **hiểu**, rồi chuyển sang **lướt bằng tóm tắt** | **4/5 đạt.** T00660 đạt (chỉ rõ phần đúng, phần lệch). T00669 sai: tưởng ví dụ tự đặt là câu quiz. T00677 đạt. T00682 đạt. T01781 đạt (hỏi lại thì AI tóm theo hướng khác) | Người 2 |
| **HV34D7BF** | **Đều nhất:** 14 ngày học trong 5 tuần (05/11–30/11), hay vào 23h, 10h, 8h. Mở 34 video, **xem hết 7**. Mở sổ 21 lần nhưng **không viết ý nào** | Mỗi lần vào gõ "hi" (5 tin cộc lốc). Chép nguyên đề câu hỏi quiz vào khung hỏi (T00650, T00652, T00655). Hỏi "poc là gì", "agent là gì" | 22 tin: cộc lốc 5 · bấm nút 4 · đáp ngắn 2 · tự hỏi 10 · hỏi sâu 1 → **4,5% sâu** | **Chỉ nhắn nhiều**, dù đều đặn. Một lần hỏi sâu: "có cách nào giảm thiểu tối đa lần sai" (T01188) | Để **lấy đáp án** (chép đề quiz), rồi bấm "Vì sao mình chọn sai" | **3/5 đạt.** T00650 đạt (không đưa đáp án, gợi ý tự nghĩ). T00652 đạt. T00923 **từ chối nhầm**: "làm sao để đánh giá model" bị bảo ngoài bài, dù đánh giá là nội dung của khoá. T01188 đạt. T01679 sai: bảo "data cascade không phải thuật ngữ chuẩn", "ngoài bài giảng", trong khi đó là câu gợi ý trên slide | Người 2 |

**Kết luận về độ sâu:** 2/4 pro user **sâu thật** (21,6% và 25,0% tin ở mức hỏi sâu/nêu ý, cao gần gấp đôi số đông 12,7%). 2/4 **chỉ nhắn nhiều** (8,2% và 4,5%, thấp hơn số đông). Định nghĩa "pro user" bằng số đếm bắt đúng người *chủ động*, nhưng không bắt được người *sâu*. Nếu chỉ nhìn số tin, người nhắn nhiều nhất (HV2F457E, 48 tin tự viết) lại là người nông nhất về nội dung học.

## So với số đông

| | 4 pro user | Số đông (mẫu ngẫu nhiên 300 tin) |
|---|---|---|
| Tin ở mức hỏi sâu / nêu ý riêng | 8,2% · 21,6% · 25,0% · 4,5% (gộp: 25/158 = 15,8%) | 12,7% |
| Tin bấm nút | 2–59% (HVFE6ABE 59%) | 31,7% |
| Tin cộc lốc + ngoài bài | 0–29% (HV2F457E 29%) | 15,3% |

- **Điều pro user sâu làm mà số đông không làm:** (1) **tự giải thích lại** bằng lời mình rồi hỏi "đúng không" (T00660, T00662 của HV949369; T01681 của HVFE6ABE); (2) **hỏi tiếp sau câu trả lời** thay vì dừng ở nút (T01706 → T01707; T01431 → T01433 của HVFE6ABE); (3) **đem ví dụ của chính mình** (T00972, T00904 của HVFE6ABE; T00669 của HV949369). Số đông có làm, nhưng ít hơn nhiều: `neu_y_rieng` chỉ chiếm 2,7% mẫu 300.
- **Có dạy được qua thiết kế không:** có. Hai việc trên đều có thể gợi bằng giao diện. Sau khi Snoop giải thích (nhất là sau nút "Vì sao mình chọn sai"), hiện một ô "Nói lại bằng lời bạn" nối thẳng vào Sổ hiểu bài; hoặc gợi một câu hỏi tiếp dạng "vậy khi nào thì…".
- **Điều cả pro user lẫn số đông cùng làm:** xin **tóm tắt**. HV949369 có 10 tin "tóm tắt phần này", HV2F457E hỏi "nội dung chính buổi hôm nay" 3 lần (T01385, T01389, T01391). Trong mẫu 300, nhãn B `dinh_huong` (tóm tắt, bài này nói gì) là một trong các nhu cầu chính (xem `3-labeling/codebook-B.md`).

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)
1. **Nhắn nhiều không có nghĩa là học sâu.** Trong 4 pro user, hai người nhắn nhiều chủ yếu bằng chào hỏi, hỏi lặp và chép đề quiz: "llm và Ai là gì?" lặp 3 lần (T01382–T01384, HV2F457E); chép nguyên đề câu hỏi quiz (T00650, T00652, HV34D7BF). Hai người còn lại tự giải thích và so sánh: tự tóm 3 loại AI bằng lời mình (T00662, HV949369); kể ví dụ đã nhờ agent push file (T00972, HVFE6ABE). Tỷ lệ tin sâu chênh 4,5% với 25,0%, dù cả 4 đều qua cùng ngưỡng "chủ động". → Không nên dùng số tin làm KPI cho AI; cần một metric đo độ sâu (như tỷ lệ `hoi_sau` + `neu_y_rieng`).
2. **AI hiểu sai ngữ cảnh ngay cả với người học giỏi: 9/20 câu trả lời chúng tôi chấm có vấn đề, theo hai kiểu lặp lại ở nhiều người.** (a) *Từ chối nhầm nội dung của khoá:* xin ví dụ chi phí chìm bị bảo "chưa có căn cứ" (T00833, HVFE6ABE); "làm sao để đánh giá model" bị bảo ngoài bài (T00923, HV34D7BF); câu gợi ý trên slide bị gọi là "ngoài bài giảng" (T01679, HV34D7BF). (b) *Hiểu câu hỏi tự do thành câu quiz:* hỏi "MCP là gì" được đáp "Bạn chọn B là đúng rồi" (T00991, HV2F457E); một ví dụ tự đặt bị coi là câu quiz (T00669, HV949369); hỏi cách tính lại nhận về đáp án quiz (T01707, HVFE6ABE). → Lỗi nằm ở cách Snoop xác định "bài đang học" và "câu quiz đang mở", không nằm ở người học.

**Đề xuất cho sản phẩm:** trước khi mở rộng tính năng AI, sửa ngữ cảnh của Snoop và đo nó như một chỉ số canh chừng. (1) Phạm vi "trong bài" phải gồm cả toàn khoá và các câu gợi ý trên slide. (2) Chỉ coi tin là về quiz khi người học đang mở quiz *và* tin nhắc tới câu đó. (3) Sau mỗi giải thích, thêm ô "Nói lại bằng lời bạn" nối vào Sổ hiểu bài, để biến kiểu học của pro user sâu thành mặc định. Chỉ số theo dõi: tỷ lệ từ chối nhầm và tỷ lệ tin `hoi_sau` + `neu_y_rieng`.

**Sự kiện còn thiếu:** **kết quả câu hỏi giữa video và quiz** (người × câu × lần thử × đúng/sai). Hiện data chỉ có dấu vết gián tiếp (tin "Vì sao mình chọn sai", cột `dang_lam_bai`). Không có nó thì không đo được "hiểu bài", chỉ đo được "đã xem" và "đã hỏi". Thứ hai là **phản hồi của người học sau mỗi câu trả lời AI** (đã hiểu / chưa hiểu): hiện không có cách nào biết một lượt hỏi đáp đã "xong việc" hay chưa.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận** (Có / Không / Chưa đủ chứng cứ): **Chưa đủ chứng cứ.** Người học đã bắt đầu phát video thì phần lớn xem hết, nhưng chỉ khoảng 1/3 quay lại bài tiếp theo. AI được dùng rộng mà nông, và chưa thấy gắn với kết quả học, nên **chưa nên mở rộng AI**. Nên đầu tư sửa chất lượng AI và bổ sung tracking trước.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **42,5%** cặp người×video được xem hết (71,4% nếu chỉ tính cặp đã phát) | Hợp các đoạn đã phát, đoạn trùng tính một lần, phủ ≥80% độ dài video | 4.930 cặp người×video đã mở (2.935 cặp đã phát >0 giây), người học thật, 07/10–30/11 |
| **34,5%** quay lại học ở tuần sau (tuần 2: 19,4%); người mở video rơi từ 489 (ngày học 1) xuống 61 (ngày học 15) | Có hành động học (phát video, nhắn AI, viết sổ) ở tuần kế tiếp tuần học đầu tiên | 377 người có đủ 1 tuần quan sát (tuần 2: 340) |
| **27,9%** người tự viết cho AI, nhưng chỉ **12,7%** tin ở mức hỏi sâu/nêu ý; nhóm chủ động với AI xem hết **73,0%** cặp đã phát, so với **78,5%** ở nhóm học đều không chủ động | Tự viết = không tính tin nút, tin chép gợi ý; mức sâu = nhãn A `hoi_sau` + `neu_y_rieng` (model, mẫu 300) | 588 người hoạt động; 300 tin mẫu ngẫu nhiên (seed 20); 69 và 163 người học ≥2 ngày |

**Một đề xuất cho đội sản phẩm:** chạy một thử nghiệm 2 tuần theo nhóm lớp thay vì mở rộng AI ngay. Nhóm thử nhận Snoop đã sửa ngữ cảnh (không từ chối nhầm, không nhầm câu quiz), bạn học AI chỉ hỏi ngược 1–2 lần ở ý chính mỗi video, và ô "Nói lại bằng lời bạn" sau mỗi giải thích. So với nhóm đối chứng ở ba chỉ số: tỷ lệ cặp xem hết, quay lại tuần sau, tỷ lệ tin sâu. Nếu không chỉ số nào tăng thì AI chưa đáng đầu tư thêm.

**Một điều tracking còn thiếu:** **kết quả đúng/sai của câu hỏi giữa video và quiz cuối ngày, theo từng người và từng lần thử, kèm lịch buổi lớp.** Thiếu cái này thì không trả lời được chữ "hiểu bài" (chỉ biết đã xem, đã hỏi) và chữ "trước buổi lớp" (không biết buổi lớp diễn ra lúc nào).
