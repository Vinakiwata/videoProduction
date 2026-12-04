# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-29T21:21:56+07:00 · **Chốt:** 2026-11-29T21:21:57+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:c804da10bdea` |
| `02_design/storyboard.yaml` | `47491c15086441f2` |
| `01_script/script.yaml` | `1b4a6df4edfa184b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 98.867s, tiếng 98.900s, lệch 0.033s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 98.867s, timing 98.900s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 98,9 s dựng theo ước tính (bản 2) qua tờ khung 25 mốc (/tmp/sx_am3.png, 0,5–96 s), đối chiếu timing.yaml. 25 khung, 0,6–7,5 s mỗi khung. Hình khớp câu đang đọc ở mọi mốc: 3 s nhà kho bay lên đúng 'đưa cả trung tâm dữ liệu lên vũ trụ'; 7 s giấy phép đúng 'bật đèn xanh'; 10 s Trái Đất + 'SpaceX: 1 triệu vệ tinh'; 14 s ổ khoá đúng 'bài toán khó nhất'; 18 s khối Starlink; 22 s '× 100'; 25 s vệ tinh '175 kW'; 29 s 'gấp đôi!'; 33–37 s nhà kho, đồng hồ điện, hàng nhà '100.000 hộ'; 41 s ngày đêm; 46–50 s lời chào 'Xin chào, người Trái Đất!'; 53 s nhiệt kế + Khỉ thắc mắc; 56 s 'Sai!'; 59 s phích; 63–67 s tản nhiệt, 4 sân; 72 s quỹ đạo 'va chạm'; 77 s phản đối + câu chê; 82 s mốc hạn; 87 s kế hoạch; 92 s 'SpaceX hay Amazon'; 96 s màn kết. Giọng thật sẽ dựng lại và duyệt lại. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được từ hình và nhãn: '1 TRIỆU VỆ TINH AI?!' → nhà kho máy chủ bay lên 'máy tính… lên vũ trụ?!' → giấy phép đóng dấu '25/11/2026 — được phép' → vành vệ tinh quanh Trái Đất 'SpaceX: 1 triệu vệ tinh' → ổ khoá 'bài toán khó nhất?' → khối 'Starlink: 10.000' → lưới '× 100' → '1 vệ tinh: 175 kW' → một cụm nhà máy so hai cụm 'gấp đôi!' → nhà kho + đồng hồ điện 'AI rất đói điện' → hàng nhà '= 100.000 hộ gia đình' → ngày đêm 'nắng gần như liên tục' → vệ tinh 'Xin chào, người Trái Đất!' → nhiệt kế 'vũ trụ lạnh, dễ làm mát?' → 'Sai!' hai ô nhiệt → phích → tản nhiệt '4 sân bóng rổ' → quỹ đạo '10.000 lần' → biển phản đối → mốc 2026/2033/2040 → kế hoạch 'chưa duyệt' → 'SpaceX' / 'Amazon' → cảm ơn, THEO DÕI. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | Animatic dựng theo thời lượng ước tính (nguồn lời: estimate), chưa có giọng bản 2 — mục chỉ nghe chấm lại khi animatic dựng với giọng thật sau vòng giọng đọc. Đã bỏ giọng nháp của kịch bản cũ (scratch_voice) để không lẫn lời cũ. Lời đã kiểm khi duyệt kịch bản: SpaceX đọc 'xơ pây ích' (chủ dự án chọn), số đọc thành chữ, 'AI' nói là 'trí tuệ nhân tạo'. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (ước tính): 0 s ảnh bìa ('1 TRIỆU', 'VỆ TINH AI?!', Trái Đất, dòng vệ tinh, Khỉ ngạc nhiên, logo, whoosh); 1 s chữ 'máy tính… lên vũ trụ?!' và trời sao; khoảng 2,8 s nhà kho máy chủ từ đáy khung bay vút lên + whoosh đúng 'đưa cả trung tâm dữ liệu lên vũ trụ'; khoảng 4 s Khỉ ngạc nhiên. Câu móc là nghịch lý (máy tính lên vũ trụ), rồi 5–11 s tin thật, rồi 11–15 s mở bí mật để dành. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản bản 2; mọi asset mới (ổ khoá, lưới 100, nhà máy điện, đồng hồ điện, hàng nhà, ô toả nhiệt dọc, phích nước có quai, dòng thời gian 3 mốc, chấm sáng) đã vẽ thử và ghép đúng ô bằng hình thật trước khi duyệt thiết kế; đã sửa nhà máy điện chìm nền, mũi tên nhiệt, đồng hồ điện che kim, ô phản đối và dòng thời gian cho đúng tỉ lệ viewBox. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính từ âm tiết theo tốc độ kênh đã hiệu chỉnh từ giọng thật (4,55 âm tiết/giây), tổng 98,9 s. Điểm vào theo âm tiết (enter.at) đã đặt theo vị trí từ khoá; design lint SẠCH. Sẽ dựng lại theo giọng thật bản 2. |
