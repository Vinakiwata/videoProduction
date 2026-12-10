# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** gau-tui-van-tay
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-10T14:56:22+07:00 · **Chốt:** 2026-12-10T14:56:24+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:7cef2288c545` |
| `02_design/storyboard.yaml` | `e27b7937ffd829cd` |
| `01_script/script.yaml` | `a0f4c914dfd73c96` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 90.867s, tiếng 90.908s, lệch 0.041s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 90.867s, timing 90.908s, lệch 0.041s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 90,9 s dựng với giọng thật (scratch = 29 đoạn vieneu-mac), 29 khung; đối chiếu ảnh ghép hình thật (/tmp/gt/c1–c3.png) với lời từng câu: đầu ngón người–gấu túi cùng câu móc; màn hình hai vân cùng 'kính hiển vi'; gấu túi trên cây cùng 'bạch đàn'; mẹ con cùng 'thú có túi'; bàn tay cùng 'hai ngón cái'; cây tiến hoá cùng 'một trăm triệu năm'; hội tụ cùng 'tiến hoá hội tụ'; mặt cắt cùng 'giảm ma sát'; ếch đông cứng cùng teaser. design lint SẠCH với giọng thật. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: vân tay người = gấu túi → gấu túi là thú có túi, hai ngón cái, đầu ngón có gờ → hai kiểu vân → vì sao? → nhà khoa học, kính hiển vi, hai vân như nhau → tinh tinh, thám tử, chưa có vụ nào → chuột túi không có, cây tiến hoá tách xa → hội tụ, hai bạn vẽ cùng tranh → tay nắm cành, chọn lá → đu xà, ma sát, rung động → dấu hỏi → mời bình luận → cá mập → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã có giọng thật: voice_source = scratch (29 đoạn, 31 câu vieneu-mac, 3 lượt mỗi câu). Câu móc 1,72 s; tỉ lệ âm tiết đếm/kịch bản 0,85–1,09; tốc độ trung vị 4,9 âm tiết/giây, không chỉnh tempo toàn bài. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là đầu ngón người và gấu túi cùng vân móc, chữ móc 4 từ 80 px + nhãn loạt 'Động vật kỳ lạ #4'; lời 'Gấu túi có vân tay giống hệt người.' vào từ 0 s cùng whoosh; câu 2 ở khoảng 1,7 s với màn hình kính hiển vi; bạn nhỏ xuất hiện trước giây 5. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản đã duyệt; asset vẽ thật, gấu túi và bàn tay theo bản chủ dự án duyệt; ba câu hỏi móc cách đều; không 2 sơ đồ liền nhau; lời kêu gọi gắn tập sau. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 90,9 s; timeline nhịp thở 0,3/0,6 s + đuôi 1 s về khoảng 100–102 s, trong khung 90–120 s chủ dự án chọn. |
