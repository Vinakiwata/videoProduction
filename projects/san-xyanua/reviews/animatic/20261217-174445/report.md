# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** san-xyanua
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-17T17:44:45+07:00 · **Chốt:** 2026-12-17T17:44:46+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:ea63cd67cf00` |
| `02_design/storyboard.yaml` | `a33a7320806444a6` |
| `01_script/script.yaml` | `6fbcf2ade03aa6a6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 60.400s, tiếng 60.394s, lệch 0.006s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 60.400s, timing 60.421s, lệch 0.021s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Animatic dựng lại theo giọng thật (lời 60,4 s). Câu dài nhất ~3,8 s; timeline thêm nghỉ giữa cảnh 1,1 s nên thành phẩm dự kiến ~69 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Thứ tự hình không đổi so với lần duyệt trước; che lời vẫn đọc được mạch: sắn, củ mì sinh ra xyanua → sao vẫn ăn được? → mìn hai ngăn → tế bào vỡ sinh khí → 3 bước → lá gấp 10 lần → đắng thì bỏ → cơ sở y tế. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Lời khớp kịch bản: số âm tiết đếm được so với kịch bản 0,88–1,27 ở 20 đoạn. S03-02 (1,27) đếm thừa do 'xi a nua' nhiều nguyên âm liền, không thiếu chữ. S06-05 lượt máy chọn chỉ 0,73 nên em kiểm 4 lượt thô (8–11 đỉnh, cùng dài 2,16 s) và dựng lại bằng lượt 3 (11 đỉnh). Chủ dự án nghe kiểm lần cuối. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0 s: rổ sắn luộc bốc hơi, khí xám bay, zoom_in, whoosh, chữ 'sắn, củ mì sinh ra xyanua'; lời móc bắt đầu ngay 0 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Thời lượng thật ~69 s, như bản thử độ dài tập cá ngựa (target 70 s ±15%). |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | voice_source = scratch: 20 đoạn giọng VieNeu thật (Xuân Vĩnh, 4 lượt mỗi câu). |
