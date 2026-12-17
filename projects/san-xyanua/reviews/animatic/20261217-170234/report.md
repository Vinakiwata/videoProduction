# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** san-xyanua
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-17T17:02:34+07:00 · **Chốt:** 2026-12-17T17:02:36+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 97/100

11 mục: 9 đạt, 1 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## Nên cải thiện (không chặn cổng)

- **ATC-C06 Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính:** Nhịp đang theo ước tính âm tiết (voice_source = estimate). → Kiểm lại nhịp ở cổng voice và timeline khi có giọng VieNeu từ máy chủ dự án.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:470300e5e1d6` |
| `02_design/storyboard.yaml` | `a33a7320806444a6` |
| `01_script/script.yaml` | `6fbcf2ade03aa6a6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 61.800s, tiếng 61.800s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 61.800s, timing 61.800s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem tờ khung mỗi 3 s (~62 s, 21 ô): khung đổi đều 2,2–3,8 s; năm khung két hai ngăn S02-01→S03-02 mỗi khung 2,2–3,8 s, không dồn. Không khung nào quá 4 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Che lời, chỉ đọc chuỗi hình và chữ: sắn, củ mì sinh ra xyanua → say sắn → sao vẫn ăn được? → 3 bước tháo ngòi → mìn hai ngăn → tách riêng hai ngăn → nguyên vẹn là vô hại → tế bào vỡ → sinh khí xyanua → cắn sống là trúng mìn → 1. bóc vỏ → 2. ngâm nước → 3. luộc mở vung → lá: gấp 10 lần → đắng thì bỏ → đến cơ sở y tế → luộc sắn nhớ mở vung. Mạch hiểu được không cần lời. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | manifest.voice_source = estimate, chưa có giọng; kiểm ở cổng voice và mix. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0 s: rổ sắn luộc bốc hơi, khí xám bay từ củ sống bẻ đôi, zoom_in, chữ 'sắn, củ mì sinh ra xyanua' + whoosh; ~3,3 s đổi sang say sắn; ~7 s câu hỏi + Khỉ thắc mắc + pop; trả lời từ ~13 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | 6 phần một mạch nhân quả; ước tính ~62 s, giọng thật dự kiến ~68 s, như bản thử độ dài tập cá ngựa. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ❌ Trượt | Nhịp đang theo ước tính âm tiết (voice_source = estimate). |
