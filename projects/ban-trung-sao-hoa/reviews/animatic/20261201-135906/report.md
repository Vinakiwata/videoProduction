# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ban-trung-sao-hoa
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-01T13:59:06+07:00 · **Chốt:** 2026-12-01T13:59:07+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:2173d0a9e5c9` |
| `02_design/storyboard.yaml` | `ca8668a61d3baac7` |
| `01_script/script.yaml` | `732a47b69b7ba617` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 97.200s, tiếng 97.200s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 97.200s, timing 97.200s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 97,2 s (nguồn lời: ước tính theo âm tiết, 4,61 âm tiết/giây) qua tờ khung mỗi 4 s (/tmp/b_am.png, 1–97 s), đối chiếu timing.yaml. 26 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s hệ Mặt Trời 'Sao Hỏa lao quanh…'; 5 s 'chưa đầy 9 phút'; 9 s 'hố rộng 45 km'; 13 s huy hiệu 1 'cùng chạy'; 17 s 'Trái Đất: gần 30 km/giây'; 21 s bệ phóng; 25 s xe khách 'như ném bóng trên xe'; 29 s elip 'chỉ cần đẩy thêm'; 33 s thanh '+ 3'; 37 s huy hiệu 2 'ngắm trước'; 41 s 'ngắm chỗ nó sẽ tới'; 45 s sân bóng; 49 s 'không bay thẳng'; 53 s lực hút; 57 s '472 triệu km'; 61 s 'đi trước 45°'; 65 s huy hiệu 3 'nắn đường'; 69 s ăng ten; 73 s tín hiệu; 77 s '3 lần nắn đường'; 81 s vùng hạ cánh + Khỉ; 85 s 'Sao Hỏa đuổi kịp tàu!'; 89 s ba thẻ; 93 s bình luận + Khỉ; 97 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: ảnh bìa '24 KM/GIÂY — SAO TÊN LỬA VẪN BẮN TRÚNG?' → '24 km mỗi giây', 'chưa đầy 9 phút', 'hố rộng 45 km / làm sao bắn trúng?' → huy hiệu 1 'cùng chạy', 'Trái Đất: gần 30 km/giây', 'tên lửa đã chạy sẵn', 'như ném bóng trên xe', 'chỉ cần đẩy thêm', 'chỉ thêm khoảng 3 km/giây' → huy hiệu 2 'ngắm trước', 'ngắm chỗ nó sẽ tới', 'như chuyền bóng', 'không bay thẳng: lượn nửa elip', 'tắt máy, Mặt Trời uốn cong', '472 triệu km / 203 ngày', 'đi trước 45° / 26 tháng một lần' → huy hiệu 3 'nắn đường', 'ăng ten theo dõi', 'tín hiệu: hơn 2 phút', '3 lần nắn đường', 'vùng hạ cánh: chừng 8 km', 'Sao Hỏa đuổi kịp tàu!' → ba thẻ tóm tắt → 'bạn sẽ gửi gì?' → 'Cảm ơn bạn đã xem!'. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng 25 đoạn sẽ gửi chủ dự án — điểm dừng 1). Chỉ nghe kịch bản vẫn hiểu mạch: đánh số 'Bí mật thứ nhất/hai/ba', số đọc thành chữ, tên tàu 'Perseverance' có cách đọc. Sẽ duyệt lại cổng này trên giọng thật trước timeline. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): 0 s ảnh bìa (chữ vẽ sẵn, Sao Hỏa có bia ngắm, tên lửa, Khỉ thắc mắc, logo) + whoosh; 1 s hệ Mặt Trời quay và câu đầu 'Sao Hỏa lao quanh Mặt Trời hai mươi bốn ki lô mét mỗi giây.' bắt đầu ngay + whoosh; 4 s Sao Hỏa lướt qua Trái Đất 'chưa đầy chín phút'. Móc là con số gây choáng rồi câu hỏi của tiêu đề ở 8–12 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 5 cảnh đúng kịch bản; mọi asset (8 cảnh, 19 sơ đồ/lớp phủ/icon) đã vẽ thử và ghép đúng ô bằng hình thật; lớp phủ dùng chung toạ độ sơ đồ quỹ đạo. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (tổng 97,2 s, 4,61 âm tiết/giây theo hồ sơ kênh, hiệu chỉnh từ giọng thật video trước). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint SẠCH. Timeline chưa khoá: sẽ dựng lại animatic trên giọng thật rồi duyệt lại trước khi khoá. |
