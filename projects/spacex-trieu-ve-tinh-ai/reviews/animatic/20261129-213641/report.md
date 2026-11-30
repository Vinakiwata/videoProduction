# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-29T21:36:41+07:00 · **Chốt:** 2026-11-29T21:36:42+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:77a56439b846` |
| `02_design/storyboard.yaml` | `47491c15086441f2` |
| `01_script/script.yaml` | `50fbde90c412c7a9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 99.800s, tiếng 99.797s, lệch 0.003s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 99.800s, timing 99.801s, lệch 0.001s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 99,8 s dựng trên giọng thật bản 2 (vieneu-mac) qua tờ khung 24 mốc (/tmp/sx_am4.png, 0,5–98 s), đối chiếu timing.yaml. 25 khung, 0,6–7,2 s mỗi khung. Hình khớp câu đang đọc ở mọi mốc: 3,5 s nhà kho bay lên đúng 'đưa cả trung tâm dữ liệu lên vũ trụ'; 7 s giấy phép + dấu đúng 'bật đèn xanh'; 10 s vành vệ tinh + 'SpaceX: 1 triệu vệ tinh' đúng 'cho phép SpaceX phóng tới một triệu vệ tinh'; 14 s ổ khoá đúng 'bài toán khó nhất'; 18 s 'Starlink: 10.000'; 22 s '× 100' đúng 'gấp một trăm lần'; 25 s '1 vệ tinh: 175 kW'; 28,5 s 'gấp đôi!' đúng 'gấp đôi tất cả nhà máy điện'; 32 s đồng hồ điện 'AI rất đói điện'; 36 s hàng nhà '100.000 hộ'; 41 s ngày đêm; 47 s vệ tinh nhỏ + 'AI đã chạy trên quỹ đạo' (lời chào vào khoảng 47,8 s đúng 'Xin chào, người Trái Đất!'); 52 s nhiệt kế + Khỉ đúng 'Vũ trụ lạnh lắm'; 56,5 s 'Sai!' + hai ô; 60 s phích; 64–68 s tản nhiệt rồi 4 sân; 72 s quỹ đạo; 77 s phản đối; 84 s mốc 2033 đúng lời; 88,5 s kế hoạch; 93 s 'giấc mơ quá lớn?'; 98 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được từ hình và nhãn: '1 TRIỆU VỆ TINH AI?!' → nhà kho máy chủ bay lên 'máy tính… lên vũ trụ?!' → giấy phép đóng dấu '25/11/2026 — được phép' → vành vệ tinh quanh Trái Đất 'SpaceX: 1 triệu vệ tinh' → ổ khoá 'bài toán khó nhất?' → khối 'Starlink: 10.000' → lưới '× 100' → '1 vệ tinh: 175 kW' → một cụm nhà máy so hai cụm 'gấp đôi!' → nhà kho + đồng hồ điện 'AI rất đói điện' → hàng nhà '= 100.000 hộ gia đình' → ngày đêm 'nắng gần như liên tục' → vệ tinh 'Xin chào, người Trái Đất!' → nhiệt kế 'vũ trụ lạnh, dễ làm mát?' → 'Sai!' hai ô nhiệt → phích → tản nhiệt '4 sân bóng rổ' → quỹ đạo '10.000 lần' → biển phản đối → mốc 2026/2033/2040 → kế hoạch 'chưa duyệt' → 'SpaceX' / 'Amazon' → cảm ơn, THEO DÕI. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | manifest.voice_source = scratch: giọng thật bản 2 VieNeu-TTS (Xuân Vĩnh +2,5 nửa cung) chủ dự án tạo từ bộ giọng, 34 câu × 3 lượt. Kiểm không cần nghe tai: đếm đỉnh âm tiết từng đoạn so với kịch bản 0,88–1,22; hai đoạn trên 1,1 (S02-01 1,15; S05-02 1,22) là do bộ đếm kịch bản tính 'Starlink', 'internet', 'Amazon', 'Viasat' là 1 âm tiết, còn cách đọc có 3 ('xơ ta linh', 'in tơ nét', 'a ma dôn', 'vi a xát') — đếm theo cách đọc thì S02-01_s2 19/19, S05-02_s1 13–14/15, s2 13–14/14: không sót, không lặp. Chỉ nghe vẫn hiểu mạch: mỗi câu nêu chủ thể, số đọc thành chữ, 'trí tuệ nhân tạo' thay 'AI'. SpaceX đọc 'xơ pây ích' (S01-02 28/29, S06-01 28/27). |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (giọng thật): 0 s ảnh bìa + whoosh; 1,0 s lời vào 'Để trí tuệ nhân tạo thông minh hơn…', chữ 'máy tính… lên vũ trụ?!'; khoảng 2,6 s nhà kho từ đáy khung bay vút lên + whoosh đúng 'đưa cả trung tâm dữ liệu lên vũ trụ'; khoảng 3,8 s Khỉ ngạc nhiên; 5,0 s giấy phép trượt lên đúng 'Và ngày hai mươi lăm…'. Móc là nghịch lý, theo sau là tin thật và bí mật để dành (11,4–16 s). |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản bản 2; mọi asset mới (ổ khoá, lưới 100, nhà máy điện, đồng hồ điện, hàng nhà, ô toả nhiệt dọc, phích nước có quai, dòng thời gian 3 mốc, chấm sáng) đã vẽ thử và ghép đúng ô bằng hình thật trước khi duyệt thiết kế; đã sửa nhà máy điện chìm nền, mũi tên nhiệt, đồng hồ điện che kim, ô phản đối và dòng thời gian cho đúng tỉ lệ viewBox. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật bản 2 (scratch = bản xử lý từ bộ giọng của chủ dự án), tổng 99,8 s, tốc độ trung vị 4,56 âm tiết/giây (đã hiệu chỉnh, kịch bản ước tính lại 98,8 s). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint vẫn SẠCH. Timeline sẽ khoá theo đúng các file này. |
