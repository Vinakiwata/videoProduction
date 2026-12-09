# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ban-do-vi-giac
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-09T19:35:50+07:00 · **Chốt:** 2026-12-09T19:35:51+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:f3daf418812e` |
| `02_design/storyboard.yaml` | `c424a0d68474fecf` |
| `01_script/script.yaml` | `1b33cc5ed24ccd7d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 38.200s, tiếng 38.186s, lệch 0.014s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 38.200s, timing 38.214s, lệch 0.014s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 38,2 s dựng với giọng thật (scratch = 13 đoạn vieneu-mac), 13 khung; tờ khung mỗi 3 giây (/tmp/vg/atc2.png): hình khớp câu đang đọc — áp phích lưỡi cùng câu móc; thìa đường cùng 'thử ngay'; nhãn đầu ngọt/cuống đắng; lưỡi đầy chấm; nụ năm múi; 1901 cùng câu 1901; sách 1942 cùng câu vẽ lại; thử vị 1974; bình luận; tập sau; màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: bản đồ bốn vùng → thử đường ở cuống lưỡi → khắp lưỡi có nụ vị → mỗi nụ đủ loại tế bào → bản đồ từ đâu? → phòng thí nghiệm xưa → đường gần phẳng → sách vẽ lại thành vùng → thử khắp lưỡi đều đúng → mời thử → tập sau → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã có giọng thật: voice_source = scratch (13 đoạn vieneu-mac, 3 lượt mỗi câu). Câu móc 1,75 s; tỉ lệ âm tiết đếm/kịch bản 0,82–1,15; tốc độ trung vị 4,58 âm tiết/giây (đã hiệu chỉnh vào kênh). Giọng chạy nhanh 4% (--tempo 1,04, giữ cao độ) để tổng video vào khung 35–42 s: tốc độ trung vị thành 4,76 âm tiết/giây, gần mức kênh trước đây (4,73). |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là áp phích lưỡi bốn vùng chiếm gần nửa khung, chữ móc 4 từ 80 px + nhãn loạt #4; lời 'Bản đồ vị giác học ở trường là sai.' vào từ 0 s cùng whoosh; câu 2 mời thử ở khoảng 1,8 s trên cận mặt bạn nhỏ; đổi hình tiếp ở khoảng 4,7 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 4 cảnh đúng kịch bản đã duyệt; asset vẽ thật và ghép đúng ô; luật khung 0, móc giữa bài, không quá 2 sơ đồ liền nhau. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 38,2 s (tempo 1,04); timeline nhịp thở ngắn 0,15/0,4 s + đuôi 1 s về khoảng 41,6 s, trong khung 35–42 s. design lint SẠCH. |
