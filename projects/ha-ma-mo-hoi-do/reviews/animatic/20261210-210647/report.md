# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ha-ma-mo-hoi-do
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-10T21:06:47+07:00 · **Chốt:** 2026-12-10T21:06:49+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:0fadb215f1a7` |
| `02_design/storyboard.yaml` | `eebec62cd822364c` |
| `01_script/script.yaml` | `95d4cee163a84e81` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 61.533s, tiếng 61.597s, lệch 0.064s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 61.533s, timing 61.597s, lệch 0.064s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 61,6 s dựng với giọng thật (scratch = 17 đoạn vieneu-mac), 17 khung; đối chiếu ảnh ghép hình thật (/tmp/hm/c1–c2.png) với lời từng câu: hà mã đỏ cùng câu móc; cận mặt cùng 'màu đỏ ấy đang cứu nó'; nắng cùng 'bí ẩn thứ nhất'; hai hà mã đực cùng 'đánh nhau rất dữ'; gạc cùng 'lau bằng gạc'; ba giọt cùng 'trong suốt… đỏ… nâu'; tia nắng bị chặn cùng 'kem chống nắng'; đĩa cùng 'ngăn vi khuẩn'; câu chốt cùng hà mã lấp lánh. design lint SẠCH với giọng thật. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: hà mã chảy chất đỏ → hai bí ẩn (nắng gắt, vết thương trong nước bùn) → vì sao? → lấy mẫu → đổi màu → hai lọ màu → lời giải: lớp đỏ chặn nắng, diệt vi khuẩn → hà mã an toàn → mời bình luận → cá mập → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã có giọng thật: voice_source = scratch (17 đoạn, 21 câu vieneu-mac, 3 lượt mỗi câu). Câu móc 1,95 s; tỉ lệ âm tiết đếm/kịch bản 0,82–1,09; tốc độ trung vị 4,58 âm tiết/giây, không chỉnh tempo. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là hà mã đỏ loáng lớn, chữ móc 4 từ 80 px + nhãn loạt 'Động vật kỳ lạ #6'; lời vào từ 0 s cùng whoosh; câu 2 ở ~2 s với cận mặt giọt đỏ chảy dưới nắng (bằng chứng ngay); bạn nhỏ xuất hiện khoảng 6 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch kịch bản 'hai bí ẩn → một lời giải' chủ dự án duyệt 20:24; hà mã theo bản chủ dự án duyệt; không quá 2 sơ đồ liền nhau; lời kêu gọi gắn tập sau. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 61,6 s; timeline nhịp thở 0,3/0,6 s + đuôi 1 s về khoảng 67–69 s — Short ngắn chủ dự án cho thử. |
