# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ca-ngua
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-17T15:04:11+07:00 · **Chốt:** 2026-12-17T15:04:12+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 97/100

11 mục: 9 đạt, 1 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## Nên cải thiện (không chặn cổng)

- **ATC-C06 Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính:** Nhịp đang theo ước tính âm tiết (voice_source = estimate). → Kiểm lại nhịp ở cổng voice và timeline khi có giọng VieNeu từ máy chủ dự án.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:f550687a760c` |
| `02_design/storyboard.yaml` | `6c0586e74d563207` |
| `01_script/script.yaml` | `aac46db76a830df8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 62.267s, tiếng 62.250s, lệch 0.017s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 62.267s, timing 62.300s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem tờ khung mỗi 3 s (62,3 s, 21 ô): khung đổi đều 2,5–4,2 s; bốn khung mặt cắt túi S03-01→S03-04 mỗi khung ~3,1–3,8 s, không dồn. Không khung nào quá 4,2 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Che lời, chỉ đọc chuỗi hình và chữ: bố đang đẻ con → tới 1.000 con → sao bố mang bầu? → không chỉ là cái túi → mẹ bơm trứng vào túi bố → túi khép lại → như nhau thai → bố thở cho con → chất béo, can xi → đúng độ mặn → hormone của mẹ → chung gene mang thai → mẹ làm lứa mới → hôm sau mang bầu tiếp → đẻ liên tục → rất ít sống sót → kể họ nghe về cá ngựa. Mạch hiểu được không cần lời. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | manifest.voice_source = estimate, chưa có giọng; kiểm ở cổng voice và mix. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0 s: bố đẻ con, đàn cá con tuôn, zoom_in, chữ 'bố đang đẻ con' + whoosh; 2,5 s đổi sang đàn con đông hơn; 5,6 s câu hỏi + Khỉ thắc mắc + pop; trả lời từ 12,2 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | 6 phần một mạch nhân quả; ước tính 62,3 s, giọng thật dự kiến ~70 s, đúng ý thử bản ngắn ghi trong brief. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ❌ Trượt | Nhịp đang theo ước tính âm tiết (voice_source = estimate). |
