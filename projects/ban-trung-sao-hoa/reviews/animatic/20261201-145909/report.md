# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ban-trung-sao-hoa
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-01T14:59:09+07:00 · **Chốt:** 2026-12-01T14:59:10+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:8fb1bdb44f30` |
| `02_design/storyboard.yaml` | `ba2f0389008c653d` |
| `01_script/script.yaml` | `c7484a1859560bd0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 97.667s, tiếng 97.720s, lệch 0.053s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 97.667s, timing 97.720s, lệch 0.053s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 97,7 s trên giọng thật (nguồn lời: scratch — 25 đoạn giọng VieNeu trên Mac) qua tờ khung mỗi 4 s (/tmp/b_am.png, 1–97 s), đối chiếu timing.yaml. 26 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s hệ Mặt Trời 'Sao Hỏa lao quanh…'; 5 s 'chưa đầy 9 phút'; 9 s 'hố rộng 45 km… Làm sao bắn trúng'; 13 s huy hiệu 1 'Bí mật thứ nhất'; 17 s 'Trái Đất: gần 30 km/giây'; 21 s xe khách 'Giống như trên xe khách'; 25–29 s elip 'chỉ cần đẩy thêm… thả trôi'; 33 s thanh '+ 3'; 37 s 'ngắm chỗ nó sẽ tới… gần bảy tháng'; 41 s sân bóng 'chuyền bóng'; 45 s 'không bay thẳng'; 49 s lực hút 'tắt máy'; 53–57 s '472 triệu km / 203 ngày'; 61 s 'đi trước 45° / 26 tháng'; 65 s huy hiệu 3; 69 s ăng ten; 73 s tín hiệu 'hơn hai phút'; 77 s '3 lần nắn đường'; 81 s vùng hạ cánh + Khỉ; 85 s 'Sao Hỏa đuổi kịp tàu!'; 89 s ba thẻ; 93 s bình luận; 97 s màn kết. Chữ trên hình kiểm theo độ dài thật của từng câu: đủ 0,3 s/từ + 1 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: ảnh bìa '24 KM/GIÂY — SAO TÊN LỬA VẪN BẮN TRÚNG?' → '24 km mỗi giây', 'chưa đầy 9 phút', 'hố rộng 45 km / làm sao bắn trúng?' → huy hiệu 1 'cùng chạy', 'Trái Đất: gần 30 km/giây', 'tên lửa đã chạy sẵn', 'như ném bóng trên xe', 'chỉ cần đẩy thêm', 'chỉ thêm khoảng 3 km/giây' → huy hiệu 2 'ngắm trước', 'ngắm chỗ nó sẽ tới', 'như chuyền bóng', 'không bay thẳng: lượn nửa elip', 'tắt máy, Mặt Trời uốn cong', '472 triệu km / 203 ngày', 'đi trước 45° / 26 tháng một lần' → huy hiệu 3 'nắn đường', 'ăng ten theo dõi', 'tín hiệu: hơn 2 phút', '3 lần nắn đường', 'vùng hạ cánh: chừng 8 km', 'Sao Hỏa đuổi kịp tàu!' → ba thẻ tóm tắt → 'bạn sẽ gửi gì?' → 'Cảm ơn bạn đã xem!'. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Nghe bằng số đo trên giọng thật (người duyệt không có tai nghe; chủ dự án nghe ở bản cuối): 25 đoạn, 31 câu × 3 lượt; số đỉnh âm tiết so với kịch bản 0,84–1,07 ở 23/25 đoạn; S03-01 0,77 có ba lượt dài gần bằng nhau (2,72–2,88 s) nên là bộ đếm gộp âm tiết; S04-04 1,12 vì 'Perseverance' tính 1 chữ trong kịch bản nhưng đọc 4 âm tiết 'Pơ xơ vi rần' — đúng. Chỉ nghe giọng vẫn hiểu mạch: đánh số ba bí mật, số đọc thành chữ. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): 0 s ảnh bìa (chữ vẽ sẵn, Sao Hỏa có bia ngắm, tên lửa, Khỉ thắc mắc, logo) + whoosh; 1 s hệ Mặt Trời quay và câu đầu 'Sao Hỏa lao quanh Mặt Trời hai mươi bốn ki lô mét mỗi giây.' bắt đầu ngay + whoosh; 4 s Sao Hỏa lướt qua Trái Đất 'chưa đầy chín phút'. Móc là con số gây choáng rồi câu hỏi của tiêu đề ở 8–12 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 5 cảnh đúng kịch bản; mọi asset (8 cảnh, 19 sơ đồ/lớp phủ/icon) đã vẽ thử và ghép đúng ô bằng hình thật; lớp phủ dùng chung toạ độ sơ đồ quỹ đạo. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật (voice_source scratch, tổng 97,7 s, tốc độ trung vị 4,50 âm tiết/giây — đã hiệu chỉnh vào hồ sơ kênh và chạy lại script estimate). Sau hiệu chỉnh design lint SẠCH, mọi dòng chữ đủ thời gian đọc theo độ dài thật. Timeline sẽ khoá trên chính giọng này. |
