# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** hong-hac
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-16T18:54:53+07:00 · **Chốt:** 2026-12-16T18:54:54+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:448adccb2936` |
| `02_design/storyboard.yaml` | `caafac49961d37f1` |
| `01_script/script.yaml` | `9366c7c092d8821d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 85.467s, tiếng 85.461s, lệch 0.006s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 85.467s, timing 85.500s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 85,5 s (nguồn lời: ước tính) qua tờ 14 khung (/tmp/hh_am.png, 1–80 s), đối chiếu phụ đề: 1 s khung 0 'sữa đỏ như máu?' đúng câu đảo ngược; 5 s 'tưởng chảy máu!'; 11 s 'hồng từ đâu ra?' + Khỉ thắc mắc đúng câu hỏi; 14 s 'củ cà rốt?' đúng lời hứa; 20 s 'sắc tố của cà rốt'; 24 s 'tảo, tôm, lông'; 31 s 'tấm gương'; 38 s 'cả bố lẫn mẹ'; 45 s '2–3 năm mới hồng'; 49 s 'biết trang điểm!' + Khỉ ngạc nhiên; 56 s 'xoa lên lông'; 63 s 'người cũng đổi màu?'; 70 s 'mắt vẫn trắng'; 80 s teaser bọ Namib. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: sữa đỏ → tưởng chảy máu → bố mẹ phai → hồng từ đâu? → cà rốt → không tự làm màu → sắc tố cà rốt → tảo, tôm, lông → trộn sắc tố → tấm gương → mỏ chưa lọc → cả bố lẫn mẹ → màu chảy sang con → 2–3 năm → biết trang điểm → dầu gần đuôi → xoa lên lông → cọ càng nhiều càng đậm → người cũng đổi màu → bàn tay vàng cam → mắt vẫn trắng → sữa đỏ trao màu → bọ uống sương → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: nguồn lời = estimate (bộ giọng 23 đoạn gửi chủ dự án — điểm dừng 1). Chỉ nghe kịch bản vẫn hiểu chuỗi các góc nối nhân quả, có câu chuyển ý ('Còn chim con?', 'Nhưng chuyện lạ nhất là', 'Còn củ cà rốt?'); carotenoid đọc 'ca rô tê nô ít'. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–15 s theo mở đầu 4 bước và bài học giữ chân: khung 0 đang chuyển động (giọt sữa đỏ rơi), chữ 80 px, nhãn loạt, whoosh nhẹ, lời ngay khung 0 → 2,9 s bằng chứng → 9,8 s câu hỏi → 13,3 s lời hứa; không lộ đáp án; câu trả lời đầu tiên 15,7 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch đúng mở đầu đã gửi chủ dự án 16/12 và dàn ý; mọi asset đã vẽ thật và ghép đúng ô. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (85,5 s ở 4,58 âm tiết/giây). design lint SẠCH. Timeline khoá sau khi có giọng thật. |
