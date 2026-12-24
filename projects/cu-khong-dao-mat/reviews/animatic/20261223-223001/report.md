# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** cu-khong-dao-mat
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-23T22:30:01+07:00 · **Chốt:** 2026-12-23T22:30:02+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:c856bd818e84` |
| `02_design/storyboard.yaml` | `03c1b0a169612ef6` |
| `01_script/script.yaml` | `62b351e0b7afea88` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 63.333s, tiếng 63.387s, lệch 0.054s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 63.333s, timing 63.387s, lệch 0.054s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 theo nhịp giọng thật (scratch): lời 63,4 s, tốc độ 1,04 đồng đều, trung vị 4,79 âm tiết/giây; đoạn dài S01-04, S03-03 chia hai khung. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Theo thứ tự khung: hai ống mắt → không đảo → 270° → người rách mạch → xương cổ → 5% → gom sáng → nhìn hai mắt → 7 và 14 đốt → mạch máu → Johns Hopkins → 4 mẹo đánh số → chốt → cảnh báo → tập sau → kết; chỉ nhìn nhãn vẫn theo được mạch. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | Mục cho phép na: đã đo giọng thật -16 LUFS/đoạn, lệch cao độ 2,08 nửa cung (trong khoảng các tập đã đăng 1,4–2,6), mọi câu vào lời sau 0,06–0,13 s; chủ dự án nghe ở bản cuối. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có đủ cú, ô X quang hai ống mắt, chữ 'mắt hình ống?', nhãn loạt, Khỉ thắc mắc; đổi hình ở 2,9 s và 6,0 s; nghịch lý người rách mạch và lời hứa 'xương cổ' trước giây 14. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn trước khi vẽ; cần chú ý vẽ cú giống cú thật và đầu cú là lớp riêng để quay. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng là giọng thật (80 file, 4 lượt mỗi câu), tổng lời 63,4 s. |
