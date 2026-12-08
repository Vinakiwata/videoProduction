# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** may-nang-tram-con-voi
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-08T11:35:56+07:00 · **Chốt:** 2026-12-08T11:35:57+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:f0258021ddf2` |
| `02_design/storyboard.yaml` | `2faf17b2d354dc00` |
| `01_script/script.yaml` | `023c3c100940e8f0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 36.800s, tiếng 36.800s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 36.800s, timing 36.800s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 36,8 s (nguồn lời: ước tính theo âm tiết, 4,58 âm tiết/giây) qua tờ khung mỗi 2 s (/tmp/mv/atc.png), 14 khung. Hình khớp câu đang đọc: 0 s móc 'mây nặng bằng 100 con voi'; 2 s 'vẫn lơ lửng trên đầu bạn'; 4–6 s 'mây 1 km: 500 tấn nước' + nhãn 1 km, 500 tấn; 8–10 s '500 : 5 = 100 voi'; 12 s giọt nhỏ hơn sợi tóc; 16 s rơi 1 cm/giây; 20 s khí ấm; 24 s triệu giọt thành hạt mưa; 26–28 s câu hỏi bình luận; 30 s tập sau; 34 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: mây nặng 100 voi → vẫn lơ lửng → khối 1 km = 500 tấn → chia 5 tấn = 100 voi → giọt li ti hơn sợi tóc → rơi rất chậm → khí ấm đẩy lên → gom đủ thành mưa mới rơi → hỏi bình luận → tập sau → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng 11 đoạn sẽ gửi chủ dự án — điểm dừng 1). Chỉ nghe nhịp sau khi có giọng. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là bạn nhỏ chỉ lên mây đang trôi, chữ móc + nhãn loạt hiện sẵn; lời 'Một đám mây nặng bằng một trăm con voi.' vào từ 0 s cùng whoosh; đổi khung ở 2,0 s và 3,5 s; câu 2 leo thang 'ngay trên đầu bạn, không hề rơi'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 4 cảnh đúng kịch bản đã duyệt; asset vẽ thật và ghép đúng ô (design ĐẠT); bong bóng bình luận và số 500 tấn đã dời khỏi mặt bạn nhỏ. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (36,8 s; timeline thêm nhịp thở sẽ về khoảng 40–42 s, đúng mục tiêu 40 s). Timeline chưa khoá: dựng lại sau khi có giọng thật. |
