# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** dap-xe-che-do-hoc
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-04T15:49:26+07:00 · **Chốt:** 2026-12-04T15:49:28+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:2aa2b99d3ddc` |
| `02_design/storyboard.yaml` | `630998dbcc1f39dc` |
| `01_script/script.yaml` | `fe4a08fa3e67e330` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 50.467s, tiếng 50.500s, lệch 0.033s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 50.467s, timing 50.500s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 50,5 s (nguồn lời: ước tính theo âm tiết, 4,5 âm tiết/giây) qua tờ khung mỗi 3 s (/tmp/dx_atc.png), đối chiếu timing.yaml. 15 khung. Hình khớp câu đang đọc: 0 s đạp xe + 'đạp xe 20 phút: não bật chế độ học'; 2,7 s não bật công tắc 'khoa học đo được'; 5,9 s tim và máu lên não; 9,7 s BDNF phân bón; 13,5 s kết nối mới; 17,3 s đồng hồ '20 phút đi bộ nhanh'; 20,0 s hai cột 'tập trung hơn, đọc hiểu tốt hơn'; 23,3 s hai thanh 'học từ mới nhanh hơn 20%'; 28,0 s dòng thời gian 4 tiếng + Khỉ; 32,7 s công thức; 35,4 s bạn nhỏ học 'vẫn nói được' + Khỉ; 37,6 s sáng học/chiều đạp; 41,0 s 'mỗi người một khác'; 43,9 s '20 phút' bình luận + Khỉ; 47,1 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: 'đạp xe 20 phút: não bật chế độ học' → 'khoa học đo được' → máu lên não → BDNF phân bón → kết nối mới → ba thí nghiệm có số (20 phút, 20%, 4 tiếng) → 'đạp 20 phút rồi học' → 'vẫn nói được' → 'sáng học, chiều đạp' → 'mỗi người một khác' → 'mai thử không? 20 phút' → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng 13 đoạn sẽ gửi chủ dự án — điểm dừng 1). Chỉ nghe kịch bản vẫn hiểu mạch: câu đầu là lời hứa có con số; BDNF đọc 'bê đê en ép' theo meta.pronunciation và được giải thích ngay; số đọc thành chữ. Sẽ duyệt lại cổng này trên giọng thật. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): không ảnh bìa tĩnh — khung 0 đã là bạn nhỏ đạp xe (bánh quay, cây và vạch đường trôi), bong bóng não sáng và chữ móc 72 px; lời 'Hai mươi phút đạp xe có thể giúp bạn học nhanh hơn.' vào từ 0 s cùng whoosh; 2,7 s cắt sang não bật công tắc đúng lời 'các nhà khoa học đã đo được điều này'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 5 cảnh đúng kịch bản đã duyệt (móc → trong não → ba thí nghiệm → công thức → kết); mọi asset đã vẽ thật và ghép đúng ô (design ĐẠT); bong bóng não đã dời để không đè chữ móc và đầu bạn nhỏ. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (tổng 50,5 s trong ±15% của 55 s; timeline thêm nhịp thở sẽ về gần 55 s). Điểm vào theo âm tiết đã khớp lời; design lint SẠCH. Timeline chưa khoá: sẽ dựng lại animatic trên giọng thật rồi duyệt lại. |
