# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** internet-duoi-day-bien
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-09T20:22:13+07:00 · **Chốt:** 2026-12-09T20:22:15+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:121b746f55e8` |
| `02_design/storyboard.yaml` | `cd853ff77caf1c58` |
| `01_script/script.yaml` | `a90bd80722946345` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 36.000s, tiếng 36.000s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 36.000s, timing 36.000s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 36,0 s (lời theo ước tính, chưa có giọng thật), 12 khung; tờ khung mỗi 3 giây (/tmp/ib/atc.png): hình khớp câu đang đọc — cáp đáy biển cùng câu móc; gửi ảnh sang Mỹ; hai bờ nối cáp cùng '99%'; ống nước; mặt cắt cáp cùng 'sợi thuỷ tinh'; cáp đứt cùng câu hỏi; năm tuyến 2023; mạng chậm; tàu sửa; lời mời; gấu nước; màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: bạn nhỏ gửi tin, cáp dưới đáy biển → ảnh bay đi → hai bờ nối bằng cáp → cáp nhỏ như ống nước → trong lõi là sợi sáng → cáp đứt? → năm tuyến đều hỏng → điện thoại quay mãi → tàu kéo cáp lên sửa → mời bình luận → tập sau gấu nước → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: voice_source = estimate (4,58 âm tiết/giây của kênh). Animatic sẽ dựng lại với giọng thật sau vòng giọng và duyệt lại trước cổng voice. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là sợi cáp phát sáng lớn dưới đáy biển với bạn nhỏ trên bờ, chữ móc 4 từ 80 px + nhãn loạt 'Khổng lồ #4'; lời 'Tin nhắn của bạn chạy qua đáy đại dương.' vào từ 0 s cùng whoosh; câu 2 ở 2,0 s trên cận mặt bạn nhỏ gửi ảnh; đổi hình tiếp ở 5,1 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 4 cảnh đúng kịch bản đã duyệt; asset vẽ thật và ghép đúng ô (design ĐẠT); luật khung 0, móc giữa bài, không quá 2 sơ đồ liền nhau, lời kêu gọi mới gắn tập sau. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính 36,0 s (≤ 37 s theo luật mới); timeline thêm nhịp thở và đuôi 1 s về khoảng 39–40 s, trong khung 35–42 s. |
