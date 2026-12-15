# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** hanh-khi-cay
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-15T23:44:40+07:00 · **Chốt:** 2026-12-15T23:44:41+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:4fbfb812b6cb` |
| `02_design/storyboard.yaml` | `8b17a2030630c57f` |
| `01_script/script.yaml` | `6bdd5ed53157182b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 52.200s, tiếng 52.200s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 52.200s, timing 52.200s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic (nguồn lời: ước tính theo âm tiết), đối chiếu phụ đề: khung 0 'khóc vì hành!' đúng câu móc; 'sương gì?' + Khỉ đúng câu hỏi chính; tế bào chất thứ ba, khí cay đúng câu cơ chế; dao nén đúng câu túi bị nén; chuột chũi, lựu đạn đúng câu tự vệ; mắt, nước mắt đúng câu con người; hành cười đúng câu hành không cay mắt; dao sắc, tủ lạnh đúng hai mẹo; hành yên đúng câu kết; dứa đúng câu nối. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: khóc vì hành → sương gì? → thêm chất thứ ba → khí cay mắt → nhanh hơn dao → đuổi kẻ đào bới → lựu đạn → mắt canh gác → mắt tự vệ → hành không cay mắt → dao sắc cắt chậm → để hành lạnh → không phải vì buồn → tấn công vào thịt → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: nguồn lời = estimate (bộ giọng 15 đoạn gửi chủ dự án — điểm dừng 1). Câu ngắn mỗi ý một câu như tập #2; chỉ nghe kịch bản vẫn hiểu chuỗi 4 tầng. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: khung 0 tương phản (hành tím đỏ, giọt nước mắt, nền xanh đêm), chữ 80 px, nhãn loạt, whoosh nhẹ, lời ngay khung 0 bằng khẳng định lạ nhắc 'bạn'; câu hỏi chính ~4 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch đúng dàn ý trong loat_san_xuat (tập #3, nối tỏi, dẫn sang dứa); mọi asset đã vẽ thật và ghép đúng ô. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (chưa tính nghỉ câu 0,4 s và nghỉ hỏi 0,5 s); bản thật dự kiến ~60 s. design lint SẠCH. Timeline khoá sau khi có giọng thật. |
