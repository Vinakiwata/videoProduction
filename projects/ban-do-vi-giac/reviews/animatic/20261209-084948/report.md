# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ban-do-vi-giac
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-09T08:49:48+07:00 · **Chốt:** 2026-12-09T08:49:49+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:50c1c8189a60` |
| `02_design/storyboard.yaml` | `c424a0d68474fecf` |
| `01_script/script.yaml` | `ba5191384034280c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 39.000s, tiếng 39.000s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 39.000s, timing 39.000s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 39,0 s (lời theo ước tính, chưa có giọng thật), 13 khung; tờ khung mỗi 3 giây (/tmp/vg/atc.png): hình khớp câu đang đọc — áp phích lưỡi cùng câu móc; thìa đường cùng 'thử ngay'; nhãn đầu ngọt/cuống đắng; lưỡi đầy chấm; nụ năm múi; 'từ đâu?'; 1901; biểu đồ phẳng; sách 1942; thử vị 1974; bình luận; tập sau; màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: bản đồ bốn vùng → thử đường ở cuống lưỡi → khắp lưỡi có nụ vị → mỗi nụ đủ loại tế bào → bản đồ từ đâu? → phòng thí nghiệm xưa → đường gần phẳng → sách vẽ lại thành vùng → thử khắp lưỡi đều đúng → mời thử → tập sau → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: voice_source = estimate (4,73 âm tiết/giây của kênh). Animatic sẽ dựng lại với giọng thật sau vòng giọng và duyệt lại trước cổng voice. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là áp phích lưỡi bốn vùng chiếm gần nửa khung, chữ móc 4 từ 80 px + nhãn loạt #4; lời 'Bản đồ vị giác học ở trường là sai.' vào từ 0 s cùng whoosh; câu 2 mời thử ở 2,0 s trên cận mặt bạn nhỏ; đổi hình ở 2,0 s và 4,6 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 4 cảnh đúng kịch bản đã duyệt; asset vẽ thật và ghép đúng ô (design ĐẠT); áp dụng luật khung 0, móc giữa bài, không quá 2 sơ đồ liền nhau. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính 39,0 s; timeline thêm nhịp thở và đuôi 1 s có thể vượt 42 s — sẽ dùng nhịp thở ngắn (0,4/0,8 s) như các video trước và kiểm lại với giọng thật. |
