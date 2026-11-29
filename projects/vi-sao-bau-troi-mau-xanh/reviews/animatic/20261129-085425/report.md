# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** vi-sao-bau-troi-mau-xanh
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-29T08:54:25+07:00 · **Chốt:** 2026-11-29T08:54:52+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:6428db3473d0` |
| `02_design/storyboard.yaml` | `63f545964761851b` |
| `01_script/script.yaml` | `50cbbbc4408e90a9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 47.600s, tiếng 47.600s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 47.600s, timing 47.600s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 47,6 giây (tờ khung mỗi 3 giây): nhịp đều 3–5 giây mỗi khung, ý khó (tán xạ S03, hoàng hôn S04) được tách 2 khung; không đoạn dồn (khung ngắn nhất S03-05 0,8 giây là nhịp nghỉ có chủ ý sau đáp án) hay kéo (dài nhất S04-01 5,0 giây có 5 lượt vào). Timeline sẽ thêm nhịp thở 0,6/0,9 giây và đuôi 1 giây → ~55 giây. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (bỏ phụ đề): Mặt Trời trắng + dấu hỏi → lăng kính tách màu → sóng dài/ngắn → phân tử nhỏ → tia toả mọi hướng → xanh tung toé, đỏ đi thẳng → mũi tên xanh hội tụ về Khỉ trên đồng cỏ → hai cột xanh/tím + con mắt → Trái Đất với tia trưa ngắn và tia hoàng hôn dài → hoàng hôn đỏ cam → hai ô ngày/chiều → màn kết. Mạch nhân quả đọc được từ hình và nhãn từ khoá. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nghe: lời tự đủ nghĩa, không dựa vào 'như hình này' — mỗi câu nêu đủ chủ thể ('ánh nắng', 'phân tử khí', 'ánh xanh', 'ánh đỏ', 'lúc hoàng hôn'); câu chốt S05-01 tóm cả hai hiện tượng. Không câu nào gây hiểu sai khi không thấy hình. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 giây: khung 0 ảnh bìa câu hỏi lớn + tiếng whoosh, rồi cắt sang cảnh trời với Mặt Trời phóng to (scale_in), tia nắng vẽ ra, chữ 'Màu xanh từ đâu ra?' và dấu hỏi bật — 4 thay đổi thị giác trong 5 giây; câu móc nghịch lý 'ánh nắng trông gần như trắng, vậy mà bầu trời lại xanh'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: bố cục, thứ tự ý và điểm rơi đã ổn trên animatic. Đã sửa trước ở thiết kế: hình tán xạ có cả mũi tên đỏ/vàng ngắn (không gây hiểu sai), hình học sơ đồ hoàng hôn hội tụ tại người quan sát. Việc còn lại là chi tiết vẽ SVG ở Tool 06. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (4,41 âm tiết/giây, đã hiệu chỉnh trên giọng thật Xuân Vĩnh của video trước), chưa có giọng nháp. Rủi ro: tốc độ thật lệch ±10% làm lệch điểm vào của hình; xử lý: sau khi có giọng thật (bộ giọng qua máy chủ dự án) sẽ chạy voice to-animatic, dựng lại animatic và duyệt lại cổng này theo quy trình vp-giong-doc. |
