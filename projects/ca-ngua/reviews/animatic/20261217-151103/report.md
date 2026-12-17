# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ca-ngua
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-17T15:11:03+07:00 · **Chốt:** 2026-12-17T15:11:04+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:06d94f7a48a3` |
| `02_design/storyboard.yaml` | `6c0586e74d563207` |
| `01_script/script.yaml` | `aac46db76a830df8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 59.200s, tiếng 59.254s, lệch 0.054s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 59.200s, timing 59.254s, lệch 0.054s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Animatic dựng lại theo giọng thật (lời 59,3 s). Câu dài nhất S06-01, S06-02 ~4 s; timeline thêm nghỉ giữa cảnh 1,1 s nên thành phẩm dự kiến ~68 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Thứ tự hình không đổi so với lần duyệt trước; che lời vẫn đọc được mạch: bố đang đẻ con → sao bố mang bầu? → mẹ bơm trứng → mặt cắt túi như nhau thai → hormone của mẹ → mẹ làm lứa mới → rất ít sống sót → kể về cá ngựa. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Lời khớp kịch bản: số âm tiết đếm được so với kịch bản 0,87–1,07 ở 19 đoạn, không đoạn nào thiếu chữ. Chủ dự án nghe kiểm lần cuối. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0 s: đàn cá con tuôn ra từ túi bố, zoom_in, whoosh, chữ 'bố đang đẻ con'; lời móc bắt đầu ngay 0 s; câu hỏi và Khỉ thắc mắc trước 7 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Thời lượng thật ~68 s, đúng ý thử bản ngắn ghi trong brief (target 65 s ±15%). |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | voice_source = scratch: 19 đoạn giọng VieNeu thật (Xuân Vĩnh, 4 lượt mỗi câu). |
