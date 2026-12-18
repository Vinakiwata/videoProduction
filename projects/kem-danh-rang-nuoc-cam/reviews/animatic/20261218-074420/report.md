# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** kem-danh-rang-nuoc-cam
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-18T07:44:20+07:00 · **Chốt:** 2026-12-18T07:44:21+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:40524350577f` |
| `02_design/storyboard.yaml` | `b5c6dc6a4cde479b` |
| `01_script/script.yaml` | `c767f228585721cb` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 63.400s, tiếng 63.462s, lệch 0.062s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 63.400s, timing 63.462s, lệch 0.062s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Animatic dựng lại bằng giọng thật: 63,5 s lời; câu trả lời đầu bắt đầu ở 8,9 s (trước 20 s), câu móc giữa 'vì sao chỉ một chút đắng lại khó chịu' ở 29,6 s; không đoạn dồn. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Tắt tiếng chỉ xem chữ khung: đi đúng mạch storyboard đã duyệt từ 'nước cam hoá đắng?' tới câu nối tập sau; đủ ý không cần tiếng. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nghe: lời tự đủ nghĩa; đếm đỉnh âm tiết giọng thật 0,79–1,12 ở 20/20 đoạn; ba đoạn thấp S01-04 (0,79), S02-03 (0,83), S05-02 (0,85) có 4 lượt dài gần bằng nhau (chênh ≤ 0,3 s) nên là đọc dính âm, không sót chữ; S05-03 1,12 do âm bật của "ét lờ ét". |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có chữ 'nước cam hoá đắng?' + nhãn loạt #8 và câu móc từ giây 0. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Bố cục khớp storyboard đã duyệt; Khỉ ở S01-03, S03-01, S04-02 và logo kết. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật vieneu-mac cho cả 20 đoạn, tốc độ trung vị 4,69 âm tiết/giây. |
