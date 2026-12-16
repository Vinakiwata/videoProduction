# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** dua-an-luoi
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-16T23:06:34+07:00 · **Chốt:** 2026-12-16T23:06:36+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:5b963018b589` |
| `02_design/storyboard.yaml` | `5d8308473acff417` |
| `01_script/script.yaml` | `db9e393de80b4694` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 71.267s, tiếng 71.300s, lệch 0.033s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 71.267s, timing 71.300s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic theo ước tính 71,3 s (nguồn lời: estimate) qua storyboard.png và ảnh ghép 19 khung, đối chiếu lời: khung 0 'dứa ăn lại lưỡi bạn?' đúng câu đảo ngược; 'tươi rát, hộp không' đúng bằng chứng; 'vì sao?' + Khỉ đúng câu hỏi; 'ăn không rát' đúng lời hứa; 'tấm áo mưa' câu trả lời đầu tiên 13,3 s; 'enzim cắt đạm' 20,8 s; 'ướp dứa, thịt mềm' ~34 s; 'nóng làm kéo hỏng' 40,2 s; 'nướng qua là hết rát' 48,6 s; teaser chuối 62,8 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: lưỡi bị dứa cắn → tươi rát/hộp không → vì sao? → phóng vào lưỡi thấy áo mưa lưới sợi → kéo enzim cắt lưới → lưới thủng tế bào đỏ → thịt cũng là sợi đạm → ướp dứa kéo cắt sợi, thịt mềm → nồi nấu dứa hộp → kéo duỗi trong lửa → lon dứa, lưỡi hồng → chảo nướng → lưới dệt lại → lưỡi khép vòng → quả ra hiệu → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: nguồn lời = estimate (giọng cũ đã chuyển ra ngoài dự án vì kịch bản đổi; bộ giọng mới gửi chủ dự án — điểm dừng 1). Chỉ nghe kịch bản vẫn hiểu một cơ chế đi liền mạch, câu chuyển ý 'Bắt đầu từ chính lưỡi bạn', 'Muốn tận mắt thấy', 'Còn dứa hộp?', 'Vậy muốn ăn'. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–13 s theo mở đầu 4 bước: khung 0 đang chuyển động (máy quay phóng, chấm rát, kéo), chữ 80 px, nhãn loạt, whoosh nhẹ, lời ngay khung 0 → 2,7 s bằng chứng → 6,9 s câu hỏi → 10,2 s lời hứa; không lộ đáp án; câu trả lời đầu tiên 13,3 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Làm lại toàn bộ theo nhận xét chủ dự án 16/12 tối; câu chuyện 3 câu và khung chính gửi chủ dự án duyệt trước khi thu giọng. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (71,3 s ở 4,58 âm tiết/giây). design lint SẠCH. Timeline khoá sau khi có giọng thật. |
