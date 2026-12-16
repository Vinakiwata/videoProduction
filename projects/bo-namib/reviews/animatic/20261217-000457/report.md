# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** bo-namib
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-17T00:04:57+07:00 · **Chốt:** 2026-12-17T00:04:59+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 97/100

11 mục: 9 đạt, 1 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## Nên cải thiện (không chặn cổng)

- **ATC-C06 Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính:** Toàn bộ nhịp đang theo ước tính âm tiết (voice_source = estimate). → Kiểm lại nhịp ở cổng voice/timeline khi có giọng VieNeu từ máy chủ dự án.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:31187b9d7ed3` |
| `02_design/storyboard.yaml` | `7127f04c18727b97` |
| `01_script/script.yaml` | `e4e39ae249ad48e8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 78.067s, tiếng 78.100s, lệch 0.033s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 78.067s, timing 78.100s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem tờ khung mỗi 3 s (78,1 s, 26 ô): khung đổi đều 2,5–6 s; dài nhất S06-01 (~5,7 s) và S08-02 (~5,9 s) có sương trôi/giọt nhỏ trong hình thật. Không chỗ dồn: S04-01→S04-03 ba ý cơ chế mỗi ý ~2,5–3 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Che phụ đề, chỉ đọc chuỗi hình và chữ: bọ chổng người → mưa ít → câu hỏi → lưới → biển sinh sương → lịch một giọt → đêm bọ chui lên → gió đổi → lên đỉnh → nghiêng 23° → kính lúp giọt → lăn vào miệng → 30%/20 lít → buồng sương → hạn hán → lưới Ma rốc → khép. Mạch hiểu được không cần lời. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | manifest.voice_source = estimate, chưa có giọng; kiểm ở cổng voice và mix. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0 s: bọ chổng người trong sương, sương trôi, camera zoom_in, chữ 'trồng cây chuối để uống nước?' + whoosh; 2 s đổi cảnh ống đo mưa; 5,8 s câu hỏi + Khỉ thắc mắc + pop. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Thứ tự 8 phần đúng dàn ý chủ dự án duyệt 'giữ hết'; ước tính 78,1 s, thật dự kiến ~87 s, nằm trong 75–90 s. Không còn đổi cấu trúc. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ❌ Trượt | Toàn bộ nhịp đang theo ước tính âm tiết (voice_source = estimate). |
