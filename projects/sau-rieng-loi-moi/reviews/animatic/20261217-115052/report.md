# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** sau-rieng-loi-moi
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-17T11:50:52+07:00 · **Chốt:** 2026-12-17T11:50:53+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:18d97e640d22` |
| `02_design/storyboard.yaml` | `86ac986b441d6e8f` |
| `01_script/script.yaml` | `6b88037cc213bdd0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 74.000s, tiếng 74.053s, lệch 0.053s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 74.000s, timing 74.053s, lệch 0.053s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Animatic dựng lại theo giọng thật (lời 74,1 s). Câu dài nhất S08-01 ~5,5 s có làn mùi bay; timeline thêm nghỉ giữa cảnh 1,1 s nên thành phẩm dự kiến ~86 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Thứ tự hình không đổi so với lần duyệt trước; che lời vẫn đọc được mạch: không dành cho bạn → bị cấm → mùi trứng thối? → gen làm mùi → bay xa → khách được mời → loài không mùi nứt trên cây → Monthong/Musang King → ngửi rãnh gai → thư mời cho cả khu rừng. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Lời khớp kịch bản: số âm tiết đếm được so với kịch bản 0,80–1,13 ở 25 đoạn (S06-03 1,13 là đếm thừa ở tên Musang King, không thiếu chữ). S06-02 lần đầu chỉ 0,71 (lượt chọn bị tăng tốc), đã dựng lại bằng lượt thu số 2, đọc đủ (1,06). Thấp nhất còn S03-02 (0,80): câu liệt kê 'voi, đười ươi, dơi', 'đười ươi' liền nguyên âm nên đếm gộp. Chủ dự án nghe kiểm lần cuối. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0 s: quả sầu riêng dưới gốc, làn mùi bay, zoom_in, whoosh; lời móc bắt đầu ngay 0 s; câu hỏi và Khỉ thắc mắc khoảng 7 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Thời lượng thật trong khung 75–90 s sau khi thêm nghỉ, không cần cắt. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | voice_source = scratch: 25 đoạn giọng VieNeu thật (Xuân Vĩnh, 4 lượt mỗi câu). |
