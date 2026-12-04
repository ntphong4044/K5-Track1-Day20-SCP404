# Chặng 2 · Đo và dựng dashboard

> Mọi số trong file này tính bằng code trong [`work/analysis/`](analysis/) (`common.py` chứa toàn bộ luật, `metrics.py` tính số, `dashboard.py` dựng dashboard). Chạy lại: `python work/analysis/metrics.py && python work/analysis/segments.py && python work/analysis/dashboard.py`. Bảng tổng hợp nằm ở `work/analysis/out/`, không có chữ người học.
>
> **Quy ước chung cho mọi tỷ lệ:** người học thật = bỏ nhóm `dev`, `labcoach-k3`, `(không ghi)` (N1) · khoảng tính = **07/10–30/11/2026** (N2) · "người hoạt động" = 588 người · tuần = thứ Hai–Chủ nhật, tuần đủ cuối cùng 23–29/11.

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **Activation 7 ngày** | % người xem hết (phủ ≥80% độ dài, không tính trùng) ≥1 video trong 7 ngày kể từ hành động học đầu tiên. **44,4%** (169/381) | 04 (`video_segments_flushed.cac_doan_da_xem`), 03 (`do_dai_giay`), mốc bắt đầu từ 04/05/08 | Outcome (gần) | Lần đầu người học thật sự "học xong" một đoạn bài, gần core value event ở Chặng 1 |
| 2 | **Engagement · tần suất** | Số ngày có hành động học trong mỗi tuần có hoạt động. Trung vị **1,0**, trung bình **1,6** ngày/tuần; 64,7% tuần-người chỉ có 1 ngày | 04, 05, 08 (`thoi_diem_vn` → ngày) | Output | Kiểm nhịp: người học vào theo đợt, không hằng ngày |
| 3 | **Retention tuần 1** (đủ 6 thành phần bên dưới) | **34,5%** (130/377) quay lại học ở tuần kế tiếp; tuần 2: 19,4% (66/340) | 04, 05, 08 | Outcome | Người học có quay lại bài tiếp theo của khoá không |
| 4 | **North Star · số người xem hết ≥1 video mỗi tuần** | Người có ≥1 cặp người×video phủ ≥80% trong tuần. 113 (9–15/11) → 97 (16–22/11) → **79** (23–29/11) | 04 + 03 | Outcome | Tăng con số này = nhiều người học xong bài hơn; khó "gian" bằng cách mở app hay mở video |
| 5 | **Video · tỷ lệ cặp người×video xem hết** | Cặp phủ ≥80% / cặp đã mở. **42,5%** (2.095/4.930); trên cặp đã phát >0 giây: 71,4% (2.095/2.935) | 04 + 03 | Outcome (của tính năng) | Metric chính của tính năng video, dùng luật N3 |
| 6 | **Trợ giảng AI · % người tự viết cho AI** | Người gửi ≥1 tin tự viết / người hoạt động. **27,9%** (164/588). Không tính tin bấm nút và tin chép câu gợi ý. Kèm chất lượng: chỉ **12,7%** tin ở mức `hoi_sau`/`neu_y_rieng` (mẫu 300, Chặng 3) | 05 (`cau_hoc_vien_viet`, `kieu`), nhãn A | Output (số người) + outcome (mức sâu) | Đo mức dùng thật, tách khỏi tin app tự điền |
| 7 | **Sổ hiểu bài · % người viết ý được nhận xét** | Người có ≥1 dòng ở 07 hoặc `so_hieu_bai_reviewed` / người hoạt động từ 17/11. **8,0%** (25/314) | 07, 08 | Outcome (gần) | Tự diễn đạt lại bằng lời mình là hành vi "kiến tạo", gần "hiểu bài" nhất trong data |
| 8 | **Canh chừng · độ trễ AI p90** | Phân vị 90 của `do_tre_ms`. **4,7 s** (trung vị 2,4 s, 1.636 tin) | 05 (`do_tre_ms`) | Canh chừng | Đẩy dùng AI lên thì độ trễ và chi phí tăng; người học bỏ đi nếu chờ lâu |

**Activation:** sự kiện bắt đầu = **hành động học đầu tiên** (phát video >0 giây, gửi tin, viết/nghe lại sổ) từ 07/10 · sự kiện activation = **xem hết ≥1 video** (phủ ≥80%, không tính trùng) · khung thời gian = **7 ngày**. Mẫu số: 381 người bắt đầu trước 24/11 (để đủ 7 ngày quan sát). *Không lấy ngày tạo tài khoản làm mốc:* tài khoản được tạo hàng loạt (05/11, 10/09), tính từ đó chỉ ra 3,8% (77/2.036), tức là đo việc nhập danh sách lớp chứ không đo người học.

**Retention (6 thành phần):**
1. **Ai:** người học thật (sau N1) có hành động học trong 07/10–30/11.
2. **Mốc bắt đầu:** tuần có hành động học đầu tiên (không dùng ngày tạo tài khoản).
3. **Hành vi tính là quay lại:** có ≥1 hành động học trong tuần: phát video >0 giây, hoặc gửi tin cho AI, hoặc viết/nghe lại trong Sổ hiểu bài. Chỉ đăng nhập hay mở video mà không phát thì **không** tính.
4. **Nhịp:** tuần (thứ Hai–Chủ nhật), theo kết luận nhịp ở Chặng 1 và quan sát ở N5.
5. **Kỳ đo:** tuần 1 và tuần 2 sau tuần bắt đầu.
6. **Mẫu số:** người có đủ thời gian quan sát kỳ đó (tuần bắt đầu + k ≤ tuần 23–29/11). Tuần 1: 377 người, tuần 2: 340 người.

Theo cohort: cohort 9–15/11 (245 người, đợt chính của AI20K Level 3-4) quay lại tuần 1: 38,8%, tuần 2: 22,4%. Bảng đầy đủ: `analysis/out/retention_cohort_tuan.csv`.

**North Star:** số người xem hết ≥1 video mỗi tuần · **Chỉ báo sớm:** activation 7 ngày (44,4%) · **Chỉ số canh chừng:** độ trễ AI p90 (4,7 s). Canh chừng phụ: % tin gửi AI ở mức 0–1 (57,0%) và số cặp có `video_ended` mà phủ <80% (87), để biết North Star có bị đẩy lên bằng tua hoặc bấm nút không.

> Nếu đội được thưởng theo North Star, cách "gian" là đếm `video_ended` (tua tới cuối là có) hoặc hạ ngưỡng phủ. Luật ≥80% phủ không trùng chặn được tua; muốn chặn tiếp trường hợp để video chạy ở tab ẩn thì cần thêm dấu vết (xem phần tracking còn thiếu ở Chặng 4).

## Ba giả thuyết
1. **H1.** Người học tự viết ≥1 tin cho trợ giảng AI thì xem hết video nhiều hơn, vì hỏi được chỗ vướng nên không bỏ dở.
2. **H2.** Người học viết Sổ hiểu bài thì quay lại tuần sau nhiều hơn, vì tự diễn đạt lại giúp họ thấy mình tiến bộ.
3. **H3.** Phần lớn tin gửi AI là bị động hoặc không về bài (bấm nút, cộc lốc, đáp ngắn), chỉ thiểu số là hỏi sâu hay nêu ý riêng, vì nút gợi ý sẵn có rất tiện.

Kết quả kiểm ở cuối file (mục "Giả thuyết được kiểm").

## Lọc tài khoản (Bước 2)

**Lọc 3 nhóm, 79 tài khoản** (2.115 → 2.036 tài khoản người học thật):

| Nhóm | Tài khoản | Hoạt động 07/10–30/11 | Dựa vào đâu | Quyết định |
|---|---:|---:|---|---|
| `dev` | 5 | 3 | Tên nhóm là nhóm phát triển. Hành vi: **44,7 tin chat/người hoạt động** (nhóm học chính: 3,3); 1.278 sự kiện video cho 3 người. Tin kiểu thử hệ thống (tài khoản HV11B9E8, HV3A97C8): gõ "hi" lặp hàng chục lần trong một ngày, hỏi "tôi tên là gì", "bạn nhớ tôi không" (thử bộ nhớ), gõ tiếng Trung, xúc phạm để thử phản ứng | **Bỏ** |
| `labcoach-k3` | 21 | 0 | Tài khoản coach, không phải người học. Không có dấu vết nào, nhưng phải bỏ khỏi **mẫu số** tài khoản | **Bỏ** |
| `(không ghi)` | 53 | 7 | Không thuộc danh sách lớp nào; ngày tạo lẻ tẻ (12/09, 15/09, 13/10, 17/11, 26/11, 29/11), không theo đợt nhập lớp. Hai tài khoản tạo **13/10** và hoạt động đúng 13–14/10, cùng ngày `dev` thử hệ thống dày nhất; tin của họ kiểu thử: hỏi "slide này ai làm", "hi" lặp, "mcp là gì" 3 lần liên tiếp | **Bỏ** (giữ thì xem phương án B ở N1) |
| `AI20K Level 2` | 362 | 17 | Nhóm lớp thật, ít hoạt động | Giữ |
| `2A`, `2B` | 296 | 0 | Nhóm lớp thật, gần như chưa dùng (2B có 9 dòng đăng nhập trước 07/10) | Giữ (là người học, chỉ không hoạt động) |
| `AI20K Level 3-4`, `3A`, `3B` | 1.378 | 571 | Nhóm lớp thật | Giữ |

**Các số chính đổi bao nhiêu** (cùng khoảng 07/10–30/11):

| Số | Không lọc | Bỏ dev + coach, giữ `(không ghi)` | **Bỏ cả 3 nhóm (chọn)** |
|---|---:|---:|---:|
| Người hoạt động | 598 | 595 | **588** |
| Tin gửi AI | 1.729 | 1.656 | **1.636** |
| Tin AI / người hoạt động | 2,89 | 2,78 | **2,78** |
| % cặp người×video xem hết | 41,9% | 42,3% | **42,5%** |
| % người tự viết cho AI | 28,3% | 28,1% | **27,9%** |

Tỷ lệ trung bình đổi ít (dưới 1 điểm %), nhưng **lọc làm đổi ai đứng đầu**: nếu không lọc, người nhắn nhiều nhất toàn bộ data là một tài khoản `dev` (HV11B9E8, 81 tin), và nó sẽ lọt vào danh sách pro user ở Chặng 4. Lọc quan trọng nhất ở mẫu số tài khoản (`labcoach-k3`) và ở phân nhóm, không phải ở trung bình.

Ngoài lọc tài khoản: **1.428/2.036 tài khoản người học thật (70%) không có dấu vết nào từ 07/10**; `2A`, `2B`, `labcoach-k3` hoàn toàn trống. Vì vậy không dùng tổng tài khoản làm mẫu số cho tỷ lệ dùng tính năng.

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Bỏ `dev`, `labcoach-k3`, `(không ghi)` | 588 người hoạt động; 27,9% tự viết cho AI | (a) Bỏ `dev` + coach, giữ `(không ghi)` · (b) Không lọc | (a) 595; 28,1% · (b) 598; 28,3% | `(không ghi)` không thuộc lớp nào, ngày tạo lẻ, hai tài khoản có hành vi thử trùng ngày dev thử. Không kiểm được ai là người học thật nên bỏ cả nhóm; chỉ mất 7 người (1,2%). Số đổi ít nhưng tránh lẫn tài khoản thử vào nhóm pro user |
| N2 | Ai là người hoạt động, trong khoảng nào | Có ≥1 dấu vết ở **bất kỳ** file 02/04/05/06/07/08, **chỉ trong 07/10–30/11** (khoảng mọi file 02/04/05/06 đều ghi) | 588 người; % tự viết cho AI = **27,9%** (164/588) | (a) Toàn bộ data 10/09–30/11 · (b) Chỉ tính người có hành động học (phát video, nhắn, viết sổ) | (a) 674 người; % tự viết cho AI = **37,1%** (250/674) · (b) 441 người; 37,2% (164/441) | (a) thổi phồng tỷ lệ dùng AI vì chat ghi từ 16/09, sớm hơn video (06/10) và phiên app (25/09): **73 người chỉ xuất hiện trong chat**, gần hết vào 16/09 và 19/09, trước khi các file khác ghi. Họ trông như "chỉ chat" nhưng thực ra là do file chưa ghi. (b) hợp cho câu hỏi "người học có học không", nhưng làm mẫu số nhỏ hơn và loại 147 người có vào app mà chưa học; chúng tôi giữ 147 người đó như một nhóm riêng ở Chặng 4. Mọi người hoạt động trong khoảng chọn đều có dòng ở 02, nên không có ai "chỉ chat không có phiên" |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | Đơn vị = **cặp người × video**; xem hết = hợp các đoạn trong `cac_doan_da_xem` (đoạn trùng tính một lần, cắt theo độ dài) **phủ ≥80%** `do_dai_giay`; mẫu số = cặp đã mở; bỏ 6 video không có độ dài (31 cặp) | **42,5%** (2.095/4.930 cặp) | (a) Có sự kiện `video_ended` · (b) Cộng thẳng độ dài các đoạn (không gộp trùng) ≥80% · (c) Đơn vị = mỗi lần mở: `video_ended` / `video_opened` · (d) Mẫu số = cặp đã phát >0 giây · (e) Ngưỡng 90% / 50% | (a) 40,1% · (b) 43,4% · (c) 23,1% (2.225/9.626) · (d) 71,4% · (e) 41,2% / 45,8% | `video_ended` nổ được mà không xem hết: **87 cặp** có `video_ended` nhưng phủ <80% (61 cặp phủ <50%); 73/87 cặp có tua (16 cặp tua thẳng tới ≥95% độ dài), 34/87 mở tiếp từ giữa (`mo_tu_giay` >0). Ngược lại **205 cặp** xem ≥80% mà không có `video_ended` (rời trang vài giây cuối, phần kết). Cộng thẳng sai vì đoạn xem lại bị tính nhiều lần: **946 cặp** có tổng giây phát >100% độ dài, cao nhất 7,8 lần. Đơn vị "mỗi lần mở" phạt người mở lại để xem tiếp. Ngưỡng 80 vì phân bố phủ gần như hai đỉnh (0% hoặc ~100%): đổi 80→90 chỉ giảm 1,3 điểm. Mẫu số "đã mở" vì 1.995 cặp mở rồi không phát giây nào (mở, chuyển tab); đó là một kiểu bỏ dở, không nên giấu |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | Dùng = **viết ≥1 ý và được Snoop nhận xét** (07 hoặc `so_hieu_bai_reviewed`); mẫu số = **người hoạt động từ 17/11** | **8,0%** (25/314) | (a) Dùng = mở tab sổ (`so_hieu_bai_opened`) · (b) Mẫu số = người hoạt động cả 07/10–30/11 · (c) Mẫu số = toàn bộ tài khoản | (a) 36,0% (113/314) · (b) 4,3% (25/588) · (c) 1,2% (25/2.036); mở tab/tổng tài khoản: 5,6% | Mở tab chưa phải dùng: 113 người mở mà chỉ 25 người viết. Mẫu số phải là người **có thể thấy** tính năng: sổ ra mắt 17/11, chia cho người chỉ hoạt động trước 17/11 làm tính năng mới trông tệ một cách bất công. Cả 25 người viết đều có mở tab (không ai viết mà thiếu dấu vết mở) |
| N5 | Thế nào là quay lại | Đếm **số ngày khác nhau có hành động học** (≥2 ngày = có quay lại); retention theo **tuần có hành động học** | ≥2 ngày học: **39,5%** (232/588); retention tuần 1: **34,5%** (130/377) | (a) Đếm phiên (`session_started` ≥2) · (b) Đếm ngày có **bất kỳ** dấu vết · (c) Retention theo tuần có `session_started` | (a) 55,4% (326/588) · (b) 67,7% (398/588) · (c) 27,7% (142/513) | Phiên không đáng tin để đo quay lại: **109 người có nhiều phiên hơn số ngày** (mở lại nhiều lần trong một ngày, tính là "quay lại" dù cùng một buổi). Ngược lại **94 người chỉ có ≤1 phiên nhưng có dấu vết ở ≥2 ngày** (để tab mở qua đêm, trình phát vẫn gửi dấu vết), và 16 người không có `session_started` nào. Ngày có bất kỳ dấu vết (b) tính cả ngày chỉ đăng nhập hay chỉ có bạn học AI tự hiện lời, nên cao hơn thực tế |

Câu "tin nào tính là người học hỏi AI" xử lý ở Chặng 3. Trên dashboard, thẻ "dùng trợ giảng AI" **không tính** tin bấm nút: 423 tin bôi đen slide, 103 tin "Vì sao mình chọn sai câu này?", 6 tin mẫu mới `Mình chưa rõ ý "…":` (không có trong mô tả data, xuất hiện từ 17/11), và **129 tin chép nguyên câu gợi ý trên slide** (luật 10 bộ nhãn A). Nếu tính cả tin nút thì là 34,9% (205/588).

## Kiểm tay 10 cặp người × video (Bước 4)

Chọn ngẫu nhiên 10 cặp (pandas `sample(10, random_state=20)` trên 4.930 cặp đã mở). Đọc toàn bộ dấu vết từng cặp trong `04_video_events.csv` (bản in: `analysis/out/n3_kiem_tay_10_cap_trace.txt`), kết luận bằng mắt, rồi so với luật.

| # | Cặp | Dấu vết đọc được | Kết luận tay | Luật (phủ ≥80%) | `video_ended` |
|---|---|---|---|---|---|
| 1 | HV8B8633 × d01-r1-v03 (195 s) | Mở từ 0, phát liền 0→27,7→124,2→195,1, có một lần dừng | Hết | Hết (100%) | Có |
| 2 | HVBE2A01 × d03-r2-v01 | Mở 2 lần, không có đoạn phát nào | Chưa | Chưa (0%) | Không |
| 3 | HV29842F × d08-r1-v03 (220 s) | Phát 0→205,8, tua lùi xem lại 70→92 và 192→206, rời trang ở 205,8 | Hết (bỏ 14 s cuối) | Hết (93,4%) | **Không** |
| 4 | HVE3FF21 × d14-r1-v01 | Mở 3 lần, mỗi lần chuyển tab ngay, không phát giây nào | Chưa | Chưa (0%) | Không |
| 5 | HV576963 × d03-r2-v02 | Phát 5,6 s rồi rời trang | Chưa | Chưa (3,1%) | Không |
| 6 | HVFA5331 × d14-r1-v06 (252 s) | 0→196,5 dừng, 196,5→252,4 hết | Hết | Hết (100%) | Có |
| 7 | HVC710AE × d04-r3-v06 (232 s) | Phát liền qua nhiều lần chuyển tab tới 232,4 | Hết (nhưng phát cả lúc tab ẩn) | Hết (100%) | Có |
| 8 | HVFA75C6 × d13-r1-v01 (292 s) | 0→104,7 rồi chuyển tab; mở lại không phát | Chưa | Chưa (35,9%) | Không |
| 9 | HVAB72D7 × d05-r2-v03 (225 s) | Tua lùi 3 lần xem lại đoạn 60–185; tổng giây phát 343,5 s = 153% | Hết | Hết (100% sau gộp trùng) | Có |
| 10 | HV96C2EC × d03-r2-v02 (182 s) | Phát 0→134,5 với 5 lần dừng, rồi tab ẩn hàng giờ | Chưa (bỏ 48 s cuối) | Chưa (73,7%) | Không |

**Khớp 10/10** với luật phủ ≥80%. Luật `video_ended` chỉ khớp **9/10** (sai ở cặp 3). Cặp 9 cho thấy vì sao phải gộp đoạn trùng: cộng thẳng ra 153%. Cặp 7 cho thấy giới hạn của luật: video vẫn chạy khi tab bị ẩn, nên "phát" chưa chắc là "xem". Data hiện tại không tách được trường hợp này.

## Đối chiếu với AI (Bước 4)

Công cụ: một phiên Claude riêng (agent con trong Claude Code, chế độ không dùng data để huấn luyện), chỉ được đọc `data/` và `docs/data-dictionary.md`, không xem luật hay số của nhóm. Đưa nguyên hai câu hỏi.

**Câu trả lời của AI (dán nguyên):**

> ## Tóm tắt nhanh
> - **Xem hết video: khoảng 33%.** Trong số người học có mở video, 1/3 đã xem trọn (≥90% thời lượng) ít nhất một video.
> - **Dùng trợ giảng AI: khoảng 35%.** Trong số người học có hoạt động trên app, khoảng 1/3 đã tự nhắn cho AI ít nhất một lần.
>
> Cả hai con số phụ thuộc nhiều vào việc lấy mẫu số là ai, nên bạn xem cách tính bên dưới.
>
> ---
>
> ### Trước hết: mẫu số là ai?
> - Hệ thống có 2.115 tài khoản, nhưng chỉ 686 tài khoản để lại dấu vết dùng app. Phần lớn tài khoản được tạo hàng loạt khi nhập danh sách lớp mà chưa ai dùng. Nếu chia cho 2.115 thì cả hai tỉ lệ sẽ thấp hơn thực tế rất nhiều.
> - Tôi bỏ 3 tài khoản đang hoạt động thuộc nhóm `dev` và `labcoach-k3`, vì có vẻ đây là tài khoản nội bộ.
>
> ### 1. Bao nhiêu % người học xem hết video?
> **Cách tính:**
> - Với mỗi cặp (người học, video), tôi gộp các đoạn đã phát (đoạn xem lại chỉ tính một lần), rồi chia cho độ dài video.
> - "Xem hết" nghĩa là đã xem ≥90% thời lượng.
> - Tôi không dựa vào sự kiện "video chạy tới cuối", vì người học tua tới cuối cũng tạo ra sự kiện này. Có 72 lượt như vậy dù họ mới xem chưa tới một nửa video.
> - Dữ liệu video chỉ được ghi từ 06/10 đến 30/11. 6 video không có độ dài nên tôi bỏ ra.
>
> **Kết quả:**
>
> | Cách hỏi | Kết quả |
> |---|---|
> | % người học (trong số có mở video) xem hết ít nhất 1 video | **33%** (197/591) |
> | % lượt mở video được xem hết | **41%** (khoảng 2.030/4.951 cặp người–video) |
> | Như trên, nhưng chỉ tính những lượt có ghi nhận phát video | 68% |
> | % trên toàn bộ 2.115 tài khoản | khoảng 9% |
>
> **Lưu ý:**
> - Nếu đổi ngưỡng "xem hết" từ 80% sang 95%, kết quả chỉ dao động khoảng 33–36%, nên con số khá ổn định.
> - Ngược lại, gần như không ai xem hết mọi video mình đã mở: chỉ có 3 người.
> - Một nửa số người học không xem hết video nào.
>
> ### 2. Bao nhiêu % người học dùng trợ giảng AI?
> **Cách tính:**
> - "Dùng" nghĩa là người học **tự gửi ít nhất một tin** cho AI. Tin đó có thể là câu hỏi Snoop, câu trả lời một bạn học AI, hoặc tin gọi `@tên`.
> - Tôi **không** tính việc bạn học AI tự lên tiếng trong video, vì người học chỉ nhìn thấy chứ không chủ động dùng. Nếu tính cả trường hợp này thì con số sẽ cao hơn (401 người).
> - Tôi tính trong giai đoạn từ 06/10 đến 30/11. Đây là giai đoạn mọi loại dữ liệu (chat, video, phiên dùng app) đều được ghi, nên các con số so sánh được với nhau.
>
> **Kết quả:**
>
> | Cách hỏi | Kết quả |
> |---|---|
> | % người học có hoạt động (từ 06/10) đã nhắn AI | **35%** (208/596) |
> | % người xem video đã nhắn AI | khoảng 37% (220/594) |
> | Cả giai đoạn 16/09–30/11 | 43,5% (297/683), nhưng con số này bị thổi phồng (xem lưu ý) |
> | % trên toàn bộ 2.115 tài khoản | 14% |
>
> **Lưu ý:**
> - Con số 43,5% bị thổi phồng vì chat được ghi từ 16/09, sớm hơn các dữ liệu khác. Có 75 người chỉ xuất hiện trong chat trước 30/09, lúc dữ liệu video và phiên dùng app chưa được ghi đầy đủ.
> - Mức dùng không đều: một nửa số người dùng chỉ gửi 3 tin trở xuống, và 81 người chỉ gửi đúng 1 tin.
> - Khoảng 1/4 số tin do app tự điền khi người học bấm nút (bôi đen chữ trên slide để hỏi, hoặc hỏi "vì sao chọn sai"). 30 người chỉ dùng AI qua các nút này. Tôi vẫn tính họ là có dùng.

**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- **Số của AI:** 33% người (197/591) xem hết ≥1 video với ngưỡng 90%; 41% cặp người×video.
- **Số của chúng tôi:** 42,5% cặp người×video (2.095/4.930, ngưỡng 80%); ở mức người: 35,4% người hoạt động (208/588) xem hết ≥1 video.
- **Khác ở đâu, vì sao:**
  - *Lọc:* AI chỉ bỏ `dev` và `labcoach-k3`, **giữ `(không ghi)`** mà không xét. Đây là nhóm có hành vi thử hệ thống (xem N1).
  - *Ngưỡng:* AI dùng 90%, chúng tôi dùng 80%. Vì phân bố phủ gần như hai đỉnh nên chênh lệch nhỏ: với luật của chúng tôi, ngưỡng 90% cho 196 người, rất gần con số 197 của AI.
  - *Câu hỏi bị hiểu theo một cách:* AI chọn "% người xem hết ít nhất 1 video" làm con số chính. Đó là cách đếm dễ đạt nhất (xem hết 1 trong 30 video cũng tính) và không nói gì về việc video có được xem hết hay không. Chúng tôi chọn đơn vị cặp người×video vì nó trả lời đúng câu "video có được xem hết không".
  - *Một con số AI đưa ra mà không kiểm lại được:* AI nói có "72 lượt tua tới cuối dù chưa xem nửa video". Chạy lại với đúng bộ lọc của AI, chúng tôi ra **63 cặp** có `video_ended` mà phủ <50%, không phải 72. Còn cơ chế AI nêu thì đúng: trong 87 cặp có `video_ended` mà phủ <80%, **73 cặp có tua** (16 cặp tua thẳng tới ≥95% độ dài) và 34 cặp mở tiếp từ giữa video. Bài học: AI nói đúng hướng, nhưng con số cụ thể phải kiểm lại.
  - *Ngày bắt đầu:* AI nói "từ 06/10 mọi loại dữ liệu đều được ghi", nhưng file 06 bắt đầu ghi từ 07/10.
- **Bên nào đúng hơn:** tiêu chí là (1) trả lời đúng câu hỏi về video, (2) có lọc tài khoản thử, (3) mỗi khẳng định kiểm lại được. Theo các tiêu chí đó, số của chúng tôi đúng hơn. AI làm tốt phần gộp đoạn trùng và có nêu ra các ngã rẽ về mẫu số, nhưng tự chọn hộ người hỏi cách hiểu câu hỏi.

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- **Số của AI:** 35% (208/596), có tính tin bấm nút.
- **Số của chúng tôi:** 27,9% (164/588), chỉ tính tin tự viết; nếu tính cả tin nút thì là 34,9% (205/588), gần bằng số của AI.
- **Khác ở đâu, vì sao:**
  - AI thấy có tin bấm nút nhưng **vẫn tính họ là có dùng**. Chúng tôi không tính, vì đó là câu app tự điền (luật 1 bộ nhãn A).
  - AI **không phát hiện** 129 tin chép nguyên câu gợi ý trên slide (luật 10) và mẫu nút thứ ba `Mình chưa rõ ý "…":`. Hai thứ này là tin "trông như tự viết" mà không phải tự viết.
  - AI bắt đúng chỗ tỷ lệ bị thổi phồng khi tính cả giai đoạn (43,5%, do chat ghi từ 16/09). Chỗ này trùng với ngã rẽ N2 của chúng tôi (37,1% nếu tính cả giai đoạn).
- **Kết luận:** AI ra số nhanh và có nêu vài ngã rẽ, nhưng ở mỗi ngã rẽ nó tự chọn cách mặc định (giữ `(không ghi)`, tính tin nút, lấy "≥1 video") mà không nói số đổi ra sao. Riêng câu "có tin chép câu gợi ý" thì AI không thấy được nếu không đọc kỹ từng tin.

## Dashboard (Bước 5)

**Ảnh dashboard:** [`dashboard/dashboard.png`](dashboard/dashboard.png) · **Nguồn:** [`dashboard/index.html`](dashboard/index.html). File HTML chỉ chứa số đã tổng hợp; mở bằng trình duyệt, rê chuột lên điểm hay cột để xem số. Dựng lại bằng `python work/analysis/dashboard.py`.

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| Người học hoạt động | 588 (28,9% tài khoản) | ≥1 dấu vết ở 02/04/05/06/07/08 từ 07/10–30/11 | 2.036 tài khoản người học thật | Output |
| Kích hoạt trong 7 ngày | 44,4% | Xem hết ≥1 video (phủ ≥80%) trong 7 ngày từ hành động học đầu tiên. So với cách tính từ ngày tạo tài khoản: 3,8% | 381 người bắt đầu trước 24/11 | Outcome (gần) |
| Quay lại tuần sau | 34,5% (tuần 2: 19,4%) | Có hành động học ở tuần kế tiếp tuần học đầu tiên | 377 người có đủ 1 tuần quan sát (tuần 2: 340) | Outcome |
| North Star · người xem hết ≥1 video/tuần | 79 (tuần trước 97; trước nữa 113) | Người có ≥1 cặp người×video phủ ≥80% trong tuần | Số tuyệt đối; kèm % trên người hoạt động tuần đó: 32,2% (79/245) | Outcome |
| Dùng trợ giảng AI (tự viết) | 27,9% (tính cả tin nút: 34,9%) | Gửi ≥1 tin tự viết, không tính tin nút và tin chép câu gợi ý. Chỉ 12,7% tin ở mức đào sâu | 588 người hoạt động | Output |
| Canh chừng · độ trễ AI p90 | 4,7 s (trung vị 2,4 s) | Phân vị 90 của `do_tre_ms` | 1.636 tin của người học thật từ 07/10 | Canh chừng |

### B. Theo tính năng
- **Video:** đường "còn xem" theo % độ dài video (trên 2.935 cặp đã phát): 95% cặp có phát giây đầu, **82% còn xem ở mốc 20%**, 67% xem tới giây cuối. Rơi mạnh nhất ở 20% đầu rồi đi ngang. Ngoài ra 1.995/4.930 cặp mở mà không phát giây nào. Biểu đồ thứ hai: số người mở video theo ngày học **rơi từ 489 (ngày 1) xuống 119 (ngày 8) và 61 (ngày 15)**. Bỏ dở xảy ra **giữa các ngày học** nhiều hơn là trong một video.
- **Trợ giảng AI:** biểu đồ chấm (vị trí trong video × ngày học, mỗi chấm một tin, màu tách tin tự viết và tin nút). Chấm dồn ở giây 0 (chào, "tóm tắt bài này") và ở ngày học 1–4; tin nút rải ở giữa và cuối video. Giờ gửi nhiều nhất là 22h–1h và 9h–10h. Biểu đồ thứ hai: phân bố nhãn A trên mẫu 300 tin (57,0% ở mức 0–1). Bạn học AI hiện 9.601 lượt lời (lời khác nhau theo người), người học trả lời 101 lượt (1,1%).
- **Sổ hiểu bài:** theo từng ngày từ 17/11: số người mở sổ, viết và được nhận xét, viết lại sau nhận xét. Thường 5–10 người mở/ngày, 0–4 người viết; đỉnh 27/11 có 45 người mở, 9 người viết, 7 người viết lại. Tổng: 113 người mở (36,0% của 314 người hoạt động từ 17/11), 25 người viết (8,0%), 16 người viết lại; 101 ý, trong đó 36 ý được nhờ nhận xét ≥2 lần.

### C. Phân nhóm người dùng (điền ở Chặng 4)
Có trong dashboard (bảng và biểu đồ quy mô nhóm). Định nghĩa và số: xem [`4-segments.md`](4-segments.md).

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **Người học rơi giữa các ngày học, không phải trong video.** Trong một video, 82% cặp đã phát còn xem ở mốc 20% và 67% xem tới giây cuối; nhưng số người mở video rơi từ 489 (ngày học 1) xuống 61 (ngày học 15), và chỉ 34,5% quay lại học ở tuần sau tuần đầu (130/377) | Người học vào theo đợt trước buổi lớp (trung vị 1 ngày học/tuần, Chặng 1). Khi lỡ một buổi thì không có gì kéo họ về bài kế tiếp. Video không phải chỗ tắc chính | Thử nhắc theo lịch buổi học ("bài ngày N mở rồi") và đo retention tuần 1 trước/sau. Kiểm thêm: cần lịch buổi lớp để đo đúng "học **trước** buổi lớp" (data chưa có) |
| 2 | **AI được dùng rộng nhưng nông** (kiểm H3). 27,9% người hoạt động tự viết cho AI, nhưng trên mẫu 300 tin chỉ 12,7% là hỏi sâu hay nêu ý riêng, còn 57,0% ở mức 0–1 (bấm nút 31,7%, cộc lốc/ngoài bài 15,3%, đáp ngắn 10,0%). Bạn học AI hiện 9.601 lượt lời, người học trả lời 1,1% | Nút gợi ý tiện nên thay cho việc tự đặt câu hỏi. Bạn học AI nói nhiều theo mốc video, nên người học xem như tiếng ồn | Giảm tần suất lời bạn học AI, chỉ hỏi ngược ở 1–2 ý chính mỗi video, rồi đo tỷ lệ trả lời. Sau khi bấm nút, gợi ý một câu hỏi tiếp ("vậy khi nào thì không nên…") để kéo lên `hoi_sau` |
| 3 | **Chủ động với AI không đi kèm xem hết video nhiều hơn khi cùng mức đều đặn** (kiểm H1). Thoạt nhìn H1 đúng: cặp đã phát của người tự viết cho AI xem hết 77,9% (1.645 cặp), người không viết 63,0% (1.290 cặp). Nhưng trong số người học ≥2 ngày, nhóm chủ động xem hết 73,0% (69 người), **thấp hơn** nhóm học đều không chủ động (78,5%, 163 người) | Người hỏi AI là người học đều hơn; độ đều đặn giải thích phần lớn chênh lệch, không phải AI | Chưa thể nói AI làm người học xem hết nhiều hơn. Muốn biết thì cần thử nghiệm (bật/tắt bạn học AI theo nhóm lớp) và đo xem hết, quay lại, kết quả câu hỏi giữa video |

**Giả thuyết ở Bước 1 được kiểm:**
- **H1: Sai** (sau khi kiểm soát độ đều đặn). Chênh lệch thô 77,9% vs 63,0% biến mất, thậm chí đảo chiều, khi so người học cùng ≥2 ngày (insight 3).
- **H2: Chưa đủ data.** Trong số người học tuần 16–22/11, chỉ **6 người** viết sổ. Tuần sau 1/6 quay lại (16,7%), người không viết 44/135 (32,6%). Mẫu quá nhỏ, và sổ mới ra mắt được 2 tuần.
- **H3: Đúng.** 57,0% tin ở mức 0–1, 12,7% ở mức 3–4 (nhãn model trên mẫu 300). Model khớp nhãn tay chốt 24/30 (80%) và không bao giờ đẩy tin lên mức sâu hơn nhãn chốt, nên 12,7% là cận dưới. Theo cách nhóm hiểu luật 10 thì mức 0–1 là 50,0%; kết luận không đổi (xem `3-labeling/agreement.md`).
