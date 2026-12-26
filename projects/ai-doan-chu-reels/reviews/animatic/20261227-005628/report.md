# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ai-doan-chu-reels
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-27T00:56:28+07:00 · **Chốt:** 2026-12-27T00:56:30+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:6e9c5989e76e` |
| `02_design/storyboard.yaml` | `9b8e80f627bc100a` |
| `01_script/script.yaml` | `40c5179c5984ad68` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 54.467s, tiếng 54.464s, lệch 0.003s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 54.467s, timing 54.475s, lệch 0.008s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dựng lại từ giọng thật: voice_full 54,5 s, trung vị 4,68 âm tiết/giây; design lint vẫn SẠCH với độ dài thật (DSN-A07 đạt). |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Theo thứ tự khung chỉ nhìn nhãn vẫn theo được mạch: chúc mừng… sinh nhật? → AI cũng đang đoán? → chữ dễ xảy ra nhất → kho chữ khổng lồ → đoán từng mảnh → mảnh chữ → hàng trăm lần đoán → chấm điểm, chọn 1 → hỏi 2 lần, 2 câu khác → sai mà rất chắc chắn → giống bàn phím, to hơn → kiểm lại điều quan trọng → Tập sau → kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã đo giọng thật: 14 đoạn, tỉ lệ đỉnh âm tiết/âm tiết kịch bản 0,88–1,06. Lần đầu S02-02 (1,13), S03-01 (0,83), S04-02 (0,85), S05-04 (0,83) lệch nên thử riêng 4 lượt từng câu: S02-02 (1,07/1,00/1,07/1,13) giữ t2; S03-01 (0,89/1,00/0,83/0,83) giữ t2; S04-02 (0,95/0,85/0,95/1,05) giữ t1; S05-04 (0,83/0,92/0,92/1,00) giữ t4; lượt bỏ chuyển sang recordings_loai. Mép đầu 0,02–0,08 s. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có điện thoại đang gõ với ô gợi ý sáng, chữ 'chúc mừng… sinh nhật?', nhãn loạt, Khỉ thắc mắc; câu đầu có 'bạn'; câu hỏi xong trước 6 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn trước khi dựng hoạt ảnh: nhịp thật khớp ước lượng (54,5 s so với 54,6 s), ô gợi ý khung đầu đã dời lên trên đầu ngón cái. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng là giọng thật (to-animatic); tổng 54,5 s so với ước lượng 54,6 s (bản Reels: câu cuối 2,04 s). |
