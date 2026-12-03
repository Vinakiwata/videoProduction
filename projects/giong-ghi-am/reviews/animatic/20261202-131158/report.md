# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** giong-ghi-am
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-02T13:11:58+07:00 · **Chốt:** 2026-12-02T13:11:59+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:9067f9e4852e` |
| `02_design/storyboard.yaml` | `693a1f5884c209d2` |
| `01_script/script.yaml` | `f61c2bc685db1ae5` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 99.267s, tiếng 99.301s, lệch 0.034s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 99.267s, timing 99.301s, lệch 0.034s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 99,3 s trên giọng thật (nguồn lời: scratch = 24 đoạn giọng VieNeu Xuân Vĩnh đã xử lý) qua tờ khung mỗi 4 s (/tmp/g_am2.png, 1–97 s), đối chiếu timing.yaml. 27 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s phòng ngủ 'Bạn bấm nghe lại…'; 5 s 'cao hơn, mỏng hơn'; 9 s phòng thu 'người dẫn chương trình phát thanh'; 13 s 'điện thoại không ghi sai' (đang vào); 17 s mặt cắt đầu 'hai con đường'; 21 s '1. qua không khí'; 25–29 s '2. qua xương sọ'; 33 s cột âm 'xương cộng thêm âm trầm'; 37 s 'micro: mất phần trầm'; 41 s núm BASS; 45 s nhóm bạn 'người khác nghe như micro'; 49 s 'ồm như trong thùng phuy'; 53 s thanh 'to lên tới 20 dB'; 57 s tai giữa 'cơ nhỏ nhất'; 61–65 s 'giọng mình nhỏ đi khoảng 20 dB'; 69 s phòng chấm '80 người'; 73 s 'có cả giọng của họ'; 77 s biểu đồ 'tự chấm hay hơn'; 81 s sóng rung, 85 s 'chỉ chưa quen', 89 s nhóm bạn 'giọng bạn bè vẫn nghe', 93 s 'bạn đã giật mình chưa?'; 97 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: ảnh bìa 'GIỌNG GHI ÂM SAO LẠ THẾ?' → 'đây là giọng mình sao?', 'cao hơn, mỏng hơn', 'cả người dẫn phát thanh cũng sốc', 'điện thoại không ghi sai' → 'hai con đường', '1. qua không khí', '2. qua xương sọ', 'xương cộng thêm âm trầm', 'micro: mất phần trầm', 'như vặn nhỏ nút bass', 'người khác nghe như micro' → 'thử: bịt tai rồi nói', 'ồm như trong thùng phuy', 'to lên tới 20 dB', 'cơ nhỏ nhất cơ thể', 'giọng mình nhỏ đi khoảng 20 dB' → 'vì bất ngờ', '80 người chấm giọng', 'có cả giọng của họ', 'tự chấm hay hơn', 'từ năm 1966', 'lộ cả sự hồi hộp', 'chỉ chưa quen' → 'giọng bạn bè vẫn nghe', 'bạn đã giật mình chưa?', 'Cảm ơn bạn đã xem!'. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã có giọng thật: manifest.voice_source = scratch (24 đoạn, chọn từ 3 lượt mỗi câu, tổng 99,3 s, tốc độ trung vị 4,51 âm tiết/giây). Nghe theo lời: mạch 'Con đường thứ nhất/thứ hai', 'Thử ngay', 'Chưa hết', 'Vậy sao' rõ; số đọc thành chữ; không tên nước ngoài. Kiểm từng câu bằng đếm đỉnh âm tiết × 3 lượt: tỉ lệ 0,83–1,14 so với kịch bản, ba lượt mỗi câu đếm giống nhau (vd. S01-01 15/15/15, S02-07 16/16/15) nên không có câu sót chữ; chủ dự án nghe lại ở bản cuối. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (giọng thật): 0 s ảnh bìa (chữ vẽ sẵn, bạn nhỏ sốc khi nghe điện thoại, Khỉ thắc mắc, logo) + whoosh; 1 s phòng ngủ và câu đầu 'Bạn bấm nghe lại đoạn ghi âm của chính mình, và giật mình: đây là giọng mình sao?' bắt đầu ngay + whoosh; 4,8 s 'cao hơn, mỏng hơn'. Móc là khoảnh khắc ai cũng từng trải, rồi người nổi tiếng cũng sốc và cú lật 'điện thoại không ghi sai' ở 7,5–17,8 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 5 cảnh đúng kịch bản; mọi asset (7 cảnh, 19 sơ đồ/lớp phủ/icon) đã vẽ thử và ghép đúng ô bằng hình thật; lớp phủ dùng chung toạ độ bạn nhỏ và mặt cắt đầu. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật (99,3 s; đoạn dài nhất S04-04 7,02 s, S01-03 6,3 s; ngắn nhất S05-03 2,8 s), ước tính trước đó 101,1 s lệch 1,8%. Đối chiếu từng chữ với độ dài câu thật: mọi chữ hiện ≥ 0,3 s/từ + 1 s (các chữ sát ngưỡng đã cho vào sớm hơn); design lint SẠCH. Timeline sẽ khoá trên chính giọng này. |
