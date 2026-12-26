# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** bac-ha-lanh-ao-reels
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-26T16:34:33+07:00 · **Chốt:** 2026-12-26T16:34:34+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:aa9121f926f5` |
| `02_design/storyboard.yaml` | `a2ee33caac3d12d7` |
| `01_script/script.yaml` | `d5dc04858000a174` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 58.867s, tiếng 58.858s, lệch 0.009s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 58.867s, timing 58.888s, lệch 0.021s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dựng lại từ giọng thật (voice_full 59,1 s, trung vị 4,57 âm tiết/giây); thêm nhịp thở ở timeline sẽ khoảng 66 s; các đoạn dài S02-04 (5,1 s), S03-02 (5,2 s), S04-02 (5,8 s), S05-01 (5,1 s) đã chia hai khung; design lint vẫn SẠCH với độ dài thật (DSN-A07 đạt). |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Theo thứ tự khung: không hề lạnh? → nhiệt độ không đổi → chuông báo lạnh → cổng báo lạnh → menthol mở cổng → não tin là lạnh → ớt nóng, bạc hà lạnh → giải Nô-ben → vì sao? → túi dầu trên lá → vũ khí chống sâu → chỉ đủ báo mát → nước buốt hơn → người thấy mát → thân nhiệt lại tăng → đừng tin cảm giác mát → nước và bóng râm → Tập sau: vị chát → kết; chỉ nhìn nhãn vẫn theo được mạch. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã đo giọng thật: 15 đoạn, tỉ lệ đỉnh âm tiết/âm tiết kịch bản 0,89–1,08 sau khi chọn lại lượt S01-01 (t2, 7/7), S02-03 (t1, 16/17), S03-01 (t4, 11/12); bản Reels S05-04 dùng 4 lượt câu "Theo dõi Khỉ Khám Phá…" của tập kem-danh-rang-nuoc-cam (thử riêng 4 lượt: 10/9/11/10 đỉnh, giữ t3 11/11 âm tiết, 2,04 s); mép đầu 0,00–0,08 s; ngắt câu, ngắt dấu phẩy 0,16–0,72 s. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có viên kẹo, nhiệt kế ấm, hơi lạnh, chữ 'không hề lạnh?', nhãn loạt, Khỉ thắc mắc; câu đầu 1,6 s nghe như sai; đổi hình ở 1,6 s và 4,9 s; lời hứa 'chuông báo lạnh… một giải Nô-ben' xong khoảng 9,3 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn; khi vẽ cần cho nhiệt kế khung đầu đọc được mức ấm (vạch đỏ) và hơi lạnh rõ ở cỡ điện thoại; phân tử menthol khác màu hẳn với cổng. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng giờ là giọng thật (to-animatic); tổng 59,1 s so với ước lượng 60,4 s. |
