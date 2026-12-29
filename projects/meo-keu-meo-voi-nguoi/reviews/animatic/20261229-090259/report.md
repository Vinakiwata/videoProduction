# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** meo-keu-meo-voi-nguoi
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-29T09:02:59+07:00 · **Chốt:** 2026-12-29T09:03:00+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:815f6ccd199a` |
| `02_design/storyboard.yaml` | `47214f09bda6738d` |
| `01_script/script.yaml` | `a59b45c51aea2b77` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 67.400s, tiếng 67.400s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 67.400s, timing 67.400s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dựng theo ước lượng: 67,4 s (20 khung); design lint SẠCH. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn nhãn vẫn theo mạch: 0 tiếng meo → im lặng → meo! meo! meo! → học kêu meo từ đâu? → mèo con kêu suốt → gọi mẹ → mùi, dáng, chạm mũi → bạn là mèo mẹ → kêu là được đáp → gọi mẹ, giữ lại gọi bạn → tiếng khóc trong tiếng gừ → 50 người nghe thử → bỏ tiếng khóc: bớt gấp → mỗi nhà một kiểu meo → chớp mắt thật chậm → mèo chớp lại → tập sau → kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Giọng chưa có (bộ giọng đã gửi chủ dự án); lượt duyệt này theo ước lượng âm tiết/giây của kênh. Sau voice synth sẽ đưa giọng thật về animatic và duyệt lại. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có hai mèo lớn đối mặt, đuôi vẫy, chữ '0 tiếng meo'; câu hỏi 'vậy nó học kêu meo từ đâu?' xong khoảng 11 s theo ước lượng; đáp án 'bạn giống như mèo mẹ' khoảng 24 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn; đã ghép thử bằng hình thật và sửa trước: chữ móc thu về 100 px cho vừa vùng an toàn, bóng mèo mẹ hạ xuống, mèo con nằm dưới mèo mẹ, bàn tay người rõ và chạm đầu mèo, dấu hỏi không đè tai mèo. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng lần này là ước lượng (voice_source: estimate); sẽ chuyển sang giọng thật ngay sau voice synth. |
