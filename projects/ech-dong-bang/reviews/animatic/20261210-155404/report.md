# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ech-dong-bang
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-10T15:54:04+07:00 · **Chốt:** 2026-12-10T15:54:06+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:cd23e33ea9b1` |
| `02_design/storyboard.yaml` | `cb85e1f519ddca4c` |
| `01_script/script.yaml` | `0cc8cbca95656e8d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 95.667s, tiếng 95.658s, lệch 0.009s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 95.667s, timing 95.693s, lệch 0.026s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 95,7 s dựng với giọng thật (scratch = 31 đoạn vieneu-mac), 31 khung; đối chiếu ảnh ghép hình thật (/tmp/cm/c1–c3.png) với lời từng câu: ếch đông cứng cùng câu móc; ếch nhảy cùng 'mùa xuân nó lại nhảy đi'; nhiệt kế cùng 'âm bốn mươi lăm'; mặt cắt hồ cùng 'đáy ao hồ'; mặt cắt cơ thể cùng 'băng len…', 'gan tiết đường'; tế bào cùng 'chất chống đông'; núi đường cùng 'một trăm lần'; lịch cùng 'bảy tháng'; ba bước cùng 'tim đập trước'; hà mã cùng teaser. design lint SẠCH với giọng thật. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: ếch đông cứng → tan và nhảy → rừng tuyết rất lạnh → ếch khác ở đáy hồ, ếch gỗ dưới lá → sao không chết? → băng tràn vào cơ thể, mắt trắng, tim chậm rồi ngừng → vì sao? → đường từ gan, băng chỉ ngoài tế bào, đường rất nhiều → bao lâu? → 7 tháng, rất lạnh, tích đường, tim não im lặng, 60% băng → sống lại? → tim, não, chân, chưa ai biết → đẻ trứng → mời bình luận → hà mã → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã có giọng thật: voice_source = scratch (31 đoạn, 32 câu vieneu-mac, 3 lượt mỗi câu). Câu móc 2,13 s; tỉ lệ âm tiết đếm/kịch bản 0,83–1,00; tốc độ trung vị 4,62 âm tiết/giây, không chỉnh tempo toàn bài. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là con ếch đông cứng mắt trắng lớn giữa khung, chữ móc 4 từ 80 px + nhãn loạt 'Động vật kỳ lạ #5'; lời vào từ 0 s cùng whoosh; câu 2 ở 2,5 s với ếch tan băng nhảy đi (bằng chứng ngay); bạn nhỏ xuất hiện ở khoảng 6 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản đã duyệt; asset vẽ thật, ếch theo bản chủ dự án duyệt; bốn câu hỏi móc cách 18–20 s; không quá 2 sơ đồ liền nhau; lời kêu gọi gắn tập sau. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 95,7 s; timeline nhịp thở 0,3/0,6 s + đuôi 1 s về khoảng 106–108 s, trong khung 90–120 s chủ dự án chọn. |
