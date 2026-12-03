# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** vi-sao-khong-nho-luc-be
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-30T21:32:06+07:00 · **Chốt:** 2026-11-30T21:32:07+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:bff891786c24` |
| `02_design/storyboard.yaml` | `899df2ae77dd1186` |
| `01_script/script.yaml` | `dfbbf76e708fcf0d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 99.200s, tiếng 99.200s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 99.200s, timing 99.200s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 99,2 s (nguồn lời: ước tính theo âm tiết, 4,38 âm tiết/giây) qua tờ khung mỗi 4 s (/tmp/v_am.png, 1–97 s), đối chiếu timing.yaml. 25 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s 'hơn 1.000 ngày đầu đời'; 5 s dải khung ký ức trắng 'không nhớ gì trước 3 tuổi'; 9 s não khoá 'ký ức vẫn còn?'; 13–17 s thí nghiệm đồ chơi treo nôi, '1 tuần sau: vẫn nhớ'; 21 s phòng chụp não 'Science, 2025'; 25 s hồi hải mã + ảnh lạ; 29 s phòng khách ghi lời kể; 33–37 s biểu đồ 60/40; 41 s trục thời gian 7 tuổi; 45 s tế bào mới; 49 s chuột + mạch; 53 s thư viện; 57 s '2. chưa có lời'; 61 s bong bóng từ cũ; 65 s sách không tên; 69 s chuột + ánh sáng; 73–77 s đám đông 6.641 người; 81 s ký ức ghép; 85 s 'rồi sao nữa?'; 89 s câu chốt; 93 s bình luận; 97 s màn kết. Sẽ dựng lại trên giọng thật. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: ảnh bìa 'VÌ SAO BẠN KHÔNG NHỚ LÚC LÀ EM BÉ?' → 'hơn 1.000 ngày đầu đời' → 'không nhớ gì trước 3 tuổi' → 'ký ức vẫn còn?' → 'thí nghiệm đồ chơi treo nôi', '1 tuần sau: vẫn nhớ' → 'Science, 2025: 26 em bé' → 'hồi hải mã sáng = nhớ lâu', 'từ 1 tuổi' → 'Memory, 2014: ghi lời kể lúc 3 tuổi' → '5–7 tuổi: hơn 60%', '8–9 tuổi: dưới 40%' → 'phai mạnh quanh 7 tuổi' → '1. não lớn quá nhanh' → 'Science, 2014: chuột', 'bớt tế bào mới: nhớ lâu hơn' → 'vừa viết, vừa xếp lại' → '2. chưa có lời' → 'không dùng từ mới để kể lại' → 'sách không tên: không tìm ra' → 'Science Advances, 2023', 'chuột: ký ức quay lại' → '6.641 người', 'gần 40%' → 'ký ức ghép từ ảnh, lời kể' → 'hỏi: “rồi sao nữa?”' → 'không quên vì lười, vì não lớn quá nhanh' → 'ký ức sớm nhất: mấy tuổi?' → màn kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng 24 đoạn đã gửi chủ dự án — điểm dừng 1). Chỉ nghe kịch bản vẫn hiểu mạch: mỗi câu có chủ thể (bạn, em bé, các nhà khoa học, trẻ, tế bào, chuột), số đọc thành chữ, không tên tiếng nước ngoài. Sẽ duyệt lại cổng này trên giọng thật trước timeline. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): 0 s ảnh bìa (chữ vẽ sẵn, em bé, khung ảnh mờ dần, Khỉ thắc mắc, logo) + whoosh; 1 s phòng em bé và câu đầu 'Hơn một nghìn ngày đầu đời…' bắt đầu ngay, lịch bóc bật + whoosh khoảng 1,2 s; 4 s chuyển sang dải khung ký ức trắng 'không nhớ gì trước 3 tuổi'. Móc là nghịch lý về chính người xem; 7,5–12 s gỡ hiểu lầm 'Sai rồi' và hứa 'ký ức vẫn còn'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản; mọi asset (6 cảnh có người, 20 sơ đồ) đã vẽ thử và ghép đúng ô bằng hình thật; các sơ đồ đã phóng to hết bề rộng vùng an toàn. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (tổng 99,2 s, 4,38 âm tiết/giây theo hồ sơ kênh, hiệu chỉnh từ giọng thật video tàu thép). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint SẠCH. Timeline chưa khoá: sẽ dựng lại animatic trên giọng thật rồi duyệt lại trước khi khoá. |
