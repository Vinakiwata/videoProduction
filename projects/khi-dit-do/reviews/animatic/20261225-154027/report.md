# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** khi-dit-do
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-25T15:40:27+07:00 · **Chốt:** 2026-12-25T15:40:31+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:2e8491647987` |
| `02_design/storyboard.yaml` | `9cf0e6588de3b407` |
| `01_script/script.yaml` | `bdcc618a7d49d4d7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 52.733s, tiếng 52.714s, lệch 0.019s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 52.733s, timing 52.753s, lệch 0.020s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dựng lại từ giọng thật (voice_full 52,8 s, trung vị 4,83 âm tiết/giây); thêm nhịp thở ở timeline sẽ khoảng 59 s, đúng mục tiêu 60 s; đoạn dài S02-03 (5,1 s) và S04-03 (5,1 s) đã chia hai khung; design lint vẫn SẠCH với độ dài thật (DSN-A07 đạt). |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Theo thứ tự khung: mông đỏ để làm gì? → mùa ghép đôi: đỏ hơn → ai đang nhìn? → da trần, không lông → nhiều mạch máu → màu của máu → máu dồn về → đỏ đậm hay nhạt? → nhìn lâu hơn → đỏ hơn: được chú ý → khỉ cái cũng đỏ → né áo đỏ → lấy của áo xanh → giả thuyết → mắt đọc màu da? → màu máu để khoe → Tập sau: cổ hươu → kết; chỉ nhìn nhãn vẫn theo được mạch. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã đo giọng thật: 15 đoạn, tỉ lệ đỉnh âm tiết/âm tiết kịch bản 0,88–1,04 (S05-04 chọn lượt t2, 0,92); mép đầu 0,02–0,08 s, không đoạn nào hụt chữ; ngắt câu 0,40–0,46 s ở các đoạn hai câu. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có khỉ trên cành với mông đỏ, chữ 'mông đỏ để làm gì?', nhãn loạt, Khỉ thắc mắc; câu đầu 2,0 s gỡ hiểu lầm, là câu khẳng định ngắn; đổi hình ở 2,0 s và 6,0 s; lời hứa 'câu trả lời nằm ở đôi mắt của những con khỉ khác' kết thúc trước 10 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn; khi vẽ cần làm mông đỏ đủ rõ (tương phản với lông nâu) ở ảnh bìa nhưng vẫn tế nhị, và hai ảnh mặt đực S03-01 khác độ đỏ rõ rệt ở cỡ điện thoại. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng giờ là giọng thật (to-animatic); tổng 52,8 s so với ước lượng 56,5 s (nhanh hơn 7%). |
