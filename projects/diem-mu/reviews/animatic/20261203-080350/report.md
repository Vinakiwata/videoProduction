# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** diem-mu
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-03T08:03:50+07:00 · **Chốt:** 2026-12-03T08:03:51+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:3aec6412011e` |
| `02_design/storyboard.yaml` | `5abd22c1ed9ebacb` |
| `01_script/script.yaml` | `edd13926d45af110` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 102.267s, tiếng 102.305s, lệch 0.038s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 102.267s, timing 102.305s, lệch 0.038s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 102,3 s trên giọng thật (nguồn lời: scratch = 24 đoạn giọng VieNeu Xuân Vĩnh đã xử lý) qua tờ khung mỗi 4 s (/tmp/d_am2.png, 1–101 s), đối chiếu timing.yaml. 26 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s phòng học 'mỗi mắt có một chỗ mù'; 5 s khung cảnh 'nhưng bạn chưa từng thấy'; 9 s 'não đang giấu nó'; 13 s mặt cắt mắt 'võng mạc'; 17 s võng mạc phóng to 'dây thần kinh nằm phía trước'; 21–25 s bó dây '1 triệu sợi chui ra sau'; 29 s 'điểm mù: 1,5 mm'; 33 s máy ảnh; 37 s trời đêm 'che gần 9 Mặt Trăng' + Khỉ ngạc nhiên; 41–45 s hai mắt 'chỗ này mù, mắt kia thấy'; 49 s '2. não tô vào'; 53 s đường thẳng; 57–65 s tấm thử (lời dặn, gợi ý, im lặng, 'chấm tròn biến mất!'); 69 s 'não tô bằng màu nền'; 73–77 s phòng xưa 'Mariotte'; 81 s hai mẩu giấy; 85 s triều đình; 89 s bạch tuộc; 93 s khung tranh; 97 s bình luận; 101 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: ảnh bìa 'MẮT BẠN CÓ MỘT LỖ THỦNG?' → 'mỗi mắt có một chỗ mù', 'nhưng bạn chưa từng thấy', 'não đang giấu nó' → 'võng mạc: lớp bắt sáng', 'dây thần kinh nằm phía trước', '1 triệu sợi chui ra sau', 'điểm mù: 1,5 mm', 'như dây đi trước cảm biến' → 'che gần 9 Mặt Trăng', '1. hai mắt che nhau', 'chỗ này mù, mắt kia thấy', '2. não tô vào', 'đường thẳng vẫn liền' → 'nhắm mắt trái, nhìn dấu +', 'đưa điện thoại lại gần', 'mắt phải nhìn dấu +', 'chấm tròn biến mất!', 'não tô bằng màu nền' → 'Mariotte, những năm 1660', 'hai mẩu giấy trên tường', 'trình diễn trước triều đình', 'bạch tuộc: không có điểm mù' → 'bức tranh não vẽ lại', 'chấm tròn có biến mất không?', 'Cảm ơn bạn đã xem!'. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã có giọng thật: manifest.voice_source = scratch (24 đoạn, chọn từ 3 lượt mỗi câu, tổng 102,3 s, tốc độ trung vị 4,47 âm tiết/giây). Nghe theo lời: 'Thứ nhất/Thứ hai', lời dặn phép thử từng bước rõ, 3 s lặng để làm; số đọc thành chữ; 'ma ri ốt' theo cách đọc đã khai. Kiểm từng câu bằng đếm đỉnh âm tiết × 3 lượt: tỉ lệ 0,81–1,04 so với kịch bản, ba lượt mỗi câu đếm gần như nhau (vd. S03-01 13/13/12) nên không có câu sót chữ; chủ dự án nghe lại ở bản cuối. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (giọng thật): 0 s ảnh bìa (chữ vẽ sẵn, con mắt lớn, kính lúp soi đáy mắt có lỗ, Khỉ thắc mắc, logo) + whoosh; 1 s phòng học và câu đầu 'Ngay lúc này, trong mỗi mắt bạn có một chỗ hoàn toàn không nhìn thấy gì' + whoosh, kính lúp soi vào mắt bạn nhỏ; 4,9 s 'Nó không hề nhỏ, vậy mà cả đời bạn chưa từng thấy'. Lời hứa 'bạn sẽ tự tìm thấy nó ngay trên màn hình này' ở 9–13 s giữ người xem tới phép thử. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản; mọi asset (7 cảnh, 23 sơ đồ/lớp phủ/icon/tấm thử) đã vẽ thử và ghép đúng ô bằng hình thật; tấm thử đặt dấu cộng và chấm cách nhau 63 % bề ngang để chấm biến mất ở khoảng 16 cm; gợi ý điện thoại hiện từ S04-01. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật (102,3 s; đoạn dài nhất S05-01 5,64 s, S02-04 5,45 s), ước tính trước đó 103,7 s lệch 1,4%. Đối chiếu từng chữ với độ dài câu thật: mọi chữ hiện ≥ 0,3 s/từ + 1 s (ba chữ sát ngưỡng đã cho vào sớm hơn); design lint SẠCH. Timeline sẽ khoá trên chính giọng này. |
