# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** luot-shorts-reels
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-26T15:59:58+07:00 · **Chốt:** 2026-12-26T15:59:59+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:7fe597706e04` |
| `02_design/storyboard.yaml` | `3326eef5ed7616c6` |
| `01_script/script.yaml` | `6d9b377fbda6c02b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 52.400s, tiếng 52.464s, lệch 0.064s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 52.400s, timing 52.464s, lệch 0.064s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dựng lại từ giọng thật (voice_full 52,6 s, trung vị 4,8 âm tiết/giây); thêm nhịp thở ở timeline sẽ khoảng 59 s, đúng mục tiêu 60 s; đoạn dài S02-04 (5,1 s) và S04-01 (5,0 s) đã chia hai khung; design lint vẫn SẠCH với độ dài thật (DSN-A07 đạt). |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Theo thứ tự khung: máy đánh bạc? → chán hay cực hay? → bí mật: chim bồ câu → mổ nút, có hạt → thưởng đều: có nghỉ → may rủi: mổ mãi → hết hạt vẫn mổ → máy đánh bạc → quen thuộc: im → bất ngờ: bùng lên → lần vuốt nào? → chọn riêng → chọn riêng: sáng hơn → không có trang cuối → bạn đang kéo cần → Tập sau: AI chỉ đoán → kết; chỉ nhìn nhãn vẫn theo được mạch. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã đo giọng thật: 15 đoạn, tỉ lệ đỉnh âm tiết/âm tiết kịch bản 0,89–1,08; S02-02 chọn lượt t2 (0,94), S05-04 bản Reels dùng 4 lượt câu "Theo dõi Khỉ Khám Phá…" của tập kem-danh-rang-nuoc-cam (11/11 âm tiết, 2,04 s); S01-01 chọn lượt t1 (10/10 âm tiết, 5,71 âm tiết/giây, lượt cũ 6,05 quá nhanh); mép đầu 0,00–0,08 s; ngắt câu, ngắt dấu phẩy 0,2–0,56 s. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có điện thoại ba ô quay, chữ 'máy đánh bạc?', nhãn loạt, Khỉ thắc mắc; câu đầu 2,2 s có 'bạn' và nghe như sai; đổi hình ở 2,2 s và 6,4 s; lời hứa 'bí mật nằm trong một chiếc hộp nuôi chim bồ câu' xong trước 10,6 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn; khi vẽ cần cho ô quay ở khung đầu thật giống máy đánh bạc (ba ô, viền, cần gạt ẩn ý bằng ngón tay) và bộ đếm số đủ to đọc được ở cỡ điện thoại. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng giờ là giọng thật (to-animatic); tổng 52,6 s so với ước lượng 56,2 s (nhanh hơn 7%). |
