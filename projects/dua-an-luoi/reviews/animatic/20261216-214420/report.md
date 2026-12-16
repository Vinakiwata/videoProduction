# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** dua-an-luoi
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-16T21:44:20+07:00 · **Chốt:** 2026-12-16T21:44:22+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:f6f6acdcd2a6` |
| `02_design/storyboard.yaml` | `1afc91fc696d8e6d` |
| `01_script/script.yaml` | `4b2d08346a69fe7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 76.400s, tiếng 76.400s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 76.400s, timing 76.400s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic theo ước tính (nguồn lời: estimate) qua storyboard.png và ảnh ghép 22 khung, đối chiếu lời: khung 0 'dứa ăn lại bạn?' đúng câu đảo ngược; 'tươi: không đông' đúng bằng chứng; 'cùng là dứa?' + Khỉ thắc mắc đúng câu hỏi; 'dạ dày tự ăn mình?' đúng lời hứa; 'kéo cắt đạm' đúng câu trả lời đầu tiên; 'vì sao mang kéo?' + Khỉ ngạc nhiên đúng câu hỏi giữa video; 'khiên nhầy' đúng góc dạ dày; teaser chuối. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: dứa ăn lại bạn → thạch lỏng/đông → tươi và hộp → dạ dày? → kéo cắt đạm → thạch mất khung → cắt lớp nhầy → kim → nhiệt bẻ cong kéo → hộp vô hại → nướng dứa → vì sao mang kéo → chống sâu → ướp thịt → ướp ngắn → kéo trong dạ dày → khiên nhầy → lưỡi tự lành → dứa ăn bạn thật → quả ra hiệu → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: nguồn lời = estimate (bộ giọng gửi chủ dự án — điểm dừng 1). Chỉ nghe kịch bản vẫn hiểu chuỗi các góc nối nhân quả, có câu chuyển ý ('Còn dứa hộp', 'Nhưng vì sao cây dứa', 'Còn dạ dày?'); bromelain 'brô mê lanh', pepsin 'pép xin'. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–14 s theo mở đầu 4 bước và bài học giữ chân: khung 0 đang chuyển động, chữ 80 px, nhãn loạt, whoosh nhẹ, lời ngay khung 0 → 2,9 s bằng chứng thạch → 6,0 s câu hỏi → 10,0 s lời hứa; không lộ đáp án; câu trả lời đầu tiên 13,8 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch đúng mở đầu đã gửi chủ dự án 16/12 và dàn ý; mọi asset đã vẽ thật và ghép đúng ô. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (76,4 s ở 4,58 âm tiết/giây). design lint SẠCH. Timeline khoá sau khi có giọng thật. |
