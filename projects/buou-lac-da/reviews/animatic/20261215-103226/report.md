# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** buou-lac-da
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-15T10:32:26+07:00 · **Chốt:** 2026-12-15T10:32:28+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:b03c14571b5a` |
| `02_design/storyboard.yaml` | `709e4574544b7b78` |
| `01_script/script.yaml` | `e8e4325378f7ad02` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 43.800s, tiếng 43.836s, lệch 0.036s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 43.800s, timing 43.836s, lệch 0.036s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 43,8 s dựng với giọng thật (16 đoạn vieneu-mac, nhanh hơn 15%), 17 khung; đối chiếu ảnh ghép hình thật (/tmp/ld/c1–c2.png) với lời từng câu: bướu soi rỗng cùng 'không một giọt nước'; nắng cùng 'nhiều ngày không uống'; dấu hỏi + Khỉ cùng 'nước giấu ở đâu'; dạ dày gạch cùng 'Sai!'; bướu mỡ cùng 'toàn là mỡ'; bướu xẹp, ốc đảo, giọt máu, hồng cầu, mạch máu, hồng cầu vỡ, phồng, kho mỡ, giọt nhỏ đúng từng câu lời giải. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: bướu rỗng nước → sa mạc nắng → câu hỏi → dạ dày? không → bướu? mỡ → bướu xẹp → uống nhiều → giọt máu → hồng cầu tròn/bầu dục → bầu dục trôi qua mạch → tròn vỡ → bầu dục phồng → bướu là kho → ít nước → hoàng hôn → gấu Bắc Cực → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Giọng thật: voice_source = scratch (16 đoạn, 29 câu, 4 lượt mỗi câu, chọn lượt lên xuống nhiều nhất --lively 1, tempo 1,15, ngắt câu 0,15 s / câu hỏi 0,25 s). Tốc độ trung vị 5,08 âm tiết/giây (trước đây 4,4–4,6). Design lint SẠCH với giọng thật. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: khung 0 là lạc đà to với bướu soi rỗng và giọt nước gạch chéo, chữ 'không một giọt nước!' + nhãn loạt '#10'; lời vào từ 0 s cùng whoosh; câu 2 đổi hình (nắng) với điều lạ thứ hai; câu hỏi chính ~5 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Nhịp: đổi hình mỗi 2–4 s; câu hỏi mới mỗi 3–5 s; mỗi bước lời giải mở một câu hỏi nhỏ. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Kết: câu chốt ở cảnh hoàng hôn với Khỉ vui, teaser gấu Bắc Cực, màn kết logo + 'Cảm ơn bạn đã xem!' + nút THEO DÕI. |
