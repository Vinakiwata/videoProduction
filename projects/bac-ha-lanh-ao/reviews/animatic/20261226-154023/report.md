# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** bac-ha-lanh-ao
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-26T15:40:23+07:00 · **Chốt:** 2026-12-26T15:40:24+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:209f8b79de5f` |
| `02_design/storyboard.yaml` | `664a05760cc1a95e` |
| `01_script/script.yaml` | `bb6f42075d5fcb77` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 60.400s, tiếng 60.400s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 60.400s, timing 60.400s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 60,4 s dựng theo ước lượng âm tiết, đúng mục tiêu 60 s; không khung nào > 5 s: S02-04, S04-02 (5,9 s), S03-02 (5,3 s), S05-01 (5,1 s) đã chia hai khung. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Theo thứ tự khung: không hề lạnh? → nhiệt độ không đổi → chuông báo lạnh → cổng báo lạnh → menthol mở cổng → não tin là lạnh → ớt nóng, bạc hà lạnh → giải Nô-ben → vì sao? → túi dầu trên lá → vũ khí chống sâu → chỉ đủ báo mát → nước buốt hơn → người thấy mát → thân nhiệt lại tăng → đừng tin cảm giác mát → nước và bóng râm → Tập sau: vị chát → kết; chỉ nhìn nhãn vẫn theo được mạch. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | Mục cho phép na: chưa có giọng thật; kiểm ở cổng voice. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có viên kẹo, nhiệt kế ấm, hơi lạnh, chữ 'không hề lạnh?', nhãn loạt, Khỉ thắc mắc; câu đầu 1,6 s nghe như sai; đổi hình ở 1,6 s và 4,9 s; lời hứa 'chuông báo lạnh… một giải Nô-ben' xong khoảng 9,3 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn; khi vẽ cần cho nhiệt kế khung đầu đọc được mức ấm (vạch đỏ) và hơi lạnh rõ ở cỡ điện thoại; phân tử menthol khác màu hẳn với cổng. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng là ước lượng vì chưa có giọng; sẽ dựng lại bằng to-animatic sau khi nhập giọng và duyệt lại. |
