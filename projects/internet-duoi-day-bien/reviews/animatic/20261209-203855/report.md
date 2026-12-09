# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** internet-duoi-day-bien
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-09T20:38:55+07:00 · **Chốt:** 2026-12-09T20:38:57+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:76530d85534d` |
| `02_design/storyboard.yaml` | `cd853ff77caf1c58` |
| `01_script/script.yaml` | `a90bd80722946345` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 35.267s, tiếng 35.264s, lệch 0.003s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 35.267s, timing 35.271s, lệch 0.004s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 35,3 s dựng với giọng thật (scratch = 12 đoạn vieneu-mac), 12 khung; tờ khung mỗi 3 giây (/tmp/ib/atc.png): hình khớp câu đang đọc — cáp đáy biển cùng câu móc; gửi ảnh sang Mỹ; hai bờ nối cáp cùng '99%'; ống nước; mặt cắt cáp cùng 'sợi thuỷ tinh'; cáp đứt cùng câu hỏi; năm tuyến 2023; mạng chậm; tàu sửa; lời mời; gấu nước; màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: bạn nhỏ gửi tin, cáp dưới đáy biển → ảnh bay đi → hai bờ nối bằng cáp → cáp nhỏ như ống nước → trong lõi là sợi sáng → cáp đứt? → năm tuyến đều hỏng → điện thoại quay mãi → tàu kéo cáp lên sửa → mời bình luận → tập sau gấu nước → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã có giọng thật: voice_source = scratch (12 đoạn vieneu-mac, 3 lượt mỗi câu). Câu móc 1,82 s; tỉ lệ âm tiết đếm/kịch bản 0,82–1,00; tốc độ trung vị 4,55 âm tiết/giây (gần mức kênh 4,58, không cần tăng tốc). |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là sợi cáp phát sáng lớn dưới đáy biển với bạn nhỏ trên bờ, chữ móc 4 từ 80 px + nhãn loạt 'Khổng lồ #4'; lời 'Tin nhắn của bạn chạy qua đáy đại dương.' vào từ 0 s cùng whoosh; câu 2 ở khoảng 1,9 s trên cận mặt bạn nhỏ gửi ảnh; đổi hình tiếp ở 5,1 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 4 cảnh đúng kịch bản đã duyệt; asset vẽ thật và ghép đúng ô (design ĐẠT); luật khung 0, móc giữa bài, không quá 2 sơ đồ liền nhau, lời kêu gọi mới gắn tập sau. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 35,3 s (≤ 37 s theo luật mới); timeline nhịp thở ngắn 0,15/0,4 s + đuôi 1 s về khoảng 38–39 s, trong khung 35–42 s. design lint SẠCH. |
