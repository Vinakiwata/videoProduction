# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** bach-tuoc-tim
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-17T10:16:16+07:00 · **Chốt:** 2026-12-17T10:16:18+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 97/100

11 mục: 9 đạt, 1 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## Nên cải thiện (không chặn cổng)

- **ATC-C06 Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính:** Nhịp đang theo ước tính âm tiết (voice_source = estimate). → Kiểm lại nhịp ở cổng voice và timeline khi có giọng VieNeu từ máy chủ dự án.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:77dc9ba5eb41` |
| `02_design/storyboard.yaml` | `8084e9afc2c71589` |
| `01_script/script.yaml` | `11532e3cd3e09f7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 77.067s, tiếng 77.056s, lệch 0.011s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 77.067s, timing 77.100s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem tờ khung mỗi 3 s (77,1 s, 26 ô): khung đổi đều 1,6–4,9 s; S04-01→S04-04 bốn bước cơ chế mỗi bước 2,9–3,8 s, không dồn. Đoạn dài nhất S02-02 ~4,9 s có chấm máu chạy qua mang trong hình thật. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Che lời, chỉ đọc chuỗi hình và chữ: bạch tuộc lao, tim ngừng → máy đo tắt → sao lại dừng → thà bò còn hơn bơi → 3 quả tim → tim chính → đầy máu mới bóp → hút vào, bóp phụt ra → lao tới → ép mạch máu → mạnh gấp 20–40 lần → như đạp lên ống nước → không đầy, không bóp → không chết → tim đập lại → ô xi dự trữ → chỉ vài mét → chọn bò → bò: máu chảy gấp đôi → bơi ngừng, bò khoẻ → để dành lúc thoát thân → bò để tim đập. Mạch hiểu được không cần lời. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | manifest.voice_source = estimate, chưa có giọng; kiểm ở cổng voice và mix. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0 s: bạch tuộc lao, tia nước phụt, máy quay phóng, chữ 'bơi là tim ngừng?' + whoosh; 2,7 s đổi sang máy đo; 7,8 s câu hỏi + Khỉ thắc mắc + pop; câu trả lời đầu tiên lúc ~14,7 s ('ba quả tim'). |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | 8 phần đúng một mạch nhân quả; ước tính 77,1 s, có giọng thật dự kiến ~86 s, trong khung 75–90 s. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ❌ Trượt | Nhịp đang theo ước tính âm tiết (voice_source = estimate). |
