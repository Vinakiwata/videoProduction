# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** may-nang-tram-con-voi
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-08T11:49:13+07:00 · **Chốt:** 2026-12-08T11:49:14+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:2a84b89f1d05` |
| `02_design/storyboard.yaml` | `2faf17b2d354dc00` |
| `01_script/script.yaml` | `c27e7fc9b3087ad5` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 34.733s, tiếng 34.775s, lệch 0.042s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 34.733s, timing 34.775s, lệch 0.042s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 34,8 s dựng với giọng thật (scratch = 11 đoạn vieneu-mac), 14 khung. Hình khớp câu đang đọc: móc ở 0 s; 'vẫn lơ lửng' cùng câu 2; khối 1 km và '500 tấn' cùng câu 3; '500 : 5 = 100 voi' cùng phép chia; kính lúp/sợi tóc, giọt rơi cạnh thước, khí ấm, triệu giọt thành mưa theo từng câu cảnh 3; câu hỏi bình luận; tập sau; màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: mây nặng 100 voi → vẫn lơ lửng → khối 1 km = 500 tấn → chia 5 tấn = 100 voi → giọt li ti hơn sợi tóc → rơi rất chậm → khí ấm đẩy lên → gom đủ thành mưa mới rơi → hỏi bình luận → tập sau → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã có giọng thật: voice_source = scratch (11 đoạn vieneu-mac, 3 lượt mỗi câu). Câu móc 1,74 s; ngừng sau dấu câu 0,02–0,52 s; mép đầu/cuối mọi đoạn ≥ 34 dB dưới mức đoạn, không cắt chữ. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là bạn nhỏ chỉ lên mây đang trôi, chữ móc + nhãn loạt hiện sẵn; lời 'Một đám mây nặng bằng một trăm con voi.' vào từ 0 s cùng whoosh; câu móc dài 1,74 s; đổi khung khoảng mỗi 1,4–2 s; câu 2 leo thang 'ngay trên đầu bạn, không hề rơi'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 4 cảnh đúng kịch bản đã duyệt; asset vẽ thật và ghép đúng ô (design ĐẠT); bong bóng bình luận và số 500 tấn đã dời khỏi mặt bạn nhỏ. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 34,8 s; timeline thêm nhịp thở và đuôi 1 s sẽ về khoảng 40–41 s, đúng mục tiêu 40 s. design lint SẠCH với tốc độ đọc thật. |
