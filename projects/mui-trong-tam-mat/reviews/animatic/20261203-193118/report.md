# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** mui-trong-tam-mat
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-03T19:31:18+07:00 · **Chốt:** 2026-12-03T19:31:20+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:2ebb42380b84` |
| `02_design/storyboard.yaml` | `bf6324d1d09f1e4e` |
| `01_script/script.yaml` | `385b3db9d294de42` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 114.267s, tiếng 114.261s, lệch 0.006s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 114.267s, timing 114.293s, lệch 0.026s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic dựng trên giọng thật 114,3 s (nguồn lời: scratch = giọng VieNeu đã xử lý) qua tờ khung mỗi 4 s (/tmp/mt_atc.png, 1–113 s), đối chiếu timing.yaml. 33 khung. Hình khớp câu đang đọc: 1,0 s 'chắn giữa tầm mắt suốt đời'; 5,2 s lời hứa với hai bóng mũi thoáng hiện; 8,9 s 'nhắm một mắt' (lặng từ 10,3 s); 11,8 s 'khối mờ đó là mũi' + Khỉ; 15,4 s 'mũi đổi bên!'; 17,6 s '10 đến 15%'; 22,4 s 'để ý hai góc dưới' (lặng từ 26,0 s); 27,5 s 'hai bóng mũi trong suốt'; 31,3 s '3 lý do'; 35,0 s lý do 1; 38,4 s 'mắt phải thấy'/'mắt trái thấy'; 43,3 s vùng che; 46,5 s ghép; 49,8 s 'một mắt: vẫn mờ nhạt?'; 54,0 s lý do 2; 58,7 s ngón tay; 62,3 s nhoè; 65,2 s 'lý do 3: lạ nhất'; 67,9 s não đoán trước; 71,9 s quả bóng; 75,7 s dễ đoán; 80,1 s kính; 83,7 s lấp; 87,8 s mạch máu; 91,2 s bóng mạch máu; 95,8 s vết mờ; 99,4 s 'chú ý là thấy'; 103,2 s 'Khỉ đã hứa rồi!'; 107,6 s bình luận; 111,3 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được và có câu nhử bằng chữ: 'chắn giữa tầm mắt suốt đời' → 'nhắm một mắt' → 'khối mờ đó là mũi', 'mũi đổi bên!', '10 đến 15%' → 'để ý hai góc dưới', 'hai bóng mũi trong suốt' → '3 lý do: cái cuối lạ nhất' → lý do 1 → 'một mắt: vẫn mờ nhạt?' → lý do 2 → 'lý do 3: lạ nhất' → lý do 3 → 'chú ý là thấy', 'Khỉ đã hứa rồi!', câu hỏi bình luận, màn kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Có giọng thật (manifest.voice_source = scratch, 30 đoạn từ bộ giọng chủ dự án gửi). Nghe theo số đo (xem cổng voice): đủ câu, nhịp câu nhử có ngừng 0,42–0,56 s. Hai khoảng lặng phép thử 1,5 s đúng chỗ (10,3 s và 26,0 s). |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s trên giọng thật: 0 s ảnh bìa + whoosh; 1,0 s câu bí ẩn 'Có một thứ chắn ngay giữa tầm mắt bạn suốt cả đời, mà bạn gần như chưa từng nhìn thấy' (4,2 s) + whoosh, vòng dấu hỏi bật; 5,2 s lời hứa 'đến cuối video, bạn sẽ khó quên được nó'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản làm lại; mọi asset đã vẽ thật và ghép đúng ô; với giọng thật (4,47 âm tiết/giây) design lint vẫn SẠCH (DSN-A07 đủ thời gian đọc). |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 114,3 s (đoạn giọng + 4 s lặng có chủ đích), trong ±15% của 120 s. Đã hiệu chỉnh tốc độ kênh 4,47 âm tiết/giây, chạy lại script estimate, design lint SẠCH. Sẵn sàng khoá timeline. |
