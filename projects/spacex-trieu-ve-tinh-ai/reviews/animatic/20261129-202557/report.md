# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-29T20:25:57+07:00 · **Chốt:** 2026-11-29T20:25:59+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:8adee94a56cd` |
| `02_design/storyboard.yaml` | `5e71494f470bd1f0` |
| `01_script/script.yaml` | `fbe4d1eb19a56215` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 93.133s, tiếng 93.188s, lệch 0.055s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 93.133s, timing 93.188s, lệch 0.055s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 93,2 s dựng trên giọng thật (vieneu-mac) qua tờ khung (/tmp/sx_am2.png, các mốc 3–92 s), đối chiếu timing.yaml. 21 khung, 0,6–7,6 s mỗi khung. Hình khớp câu đang đọc ở mọi mốc: 3 s giấy phép + dấu đúng câu 'cho phép SpaceX phóng'; 8 s vệ tinh + wifi gạch đúng 'Không phải để phát internet'; 13 s Trái Đất đúng 'Một triệu nhiều cỡ nào?'; 18 s lưới 60 khối đúng 'gấp gần sáu mươi lần'; 25 s nhà kho đúng 'Trung tâm dữ liệu là những nhà kho'; 32 s ngày đêm đúng 'ranh giới ngày và đêm'; 40 s vệ tinh '175 kW'; 48 s toả nhiệt đúng 'Chân không không có không khí'; 55 s tản nhiệt '1.600 m²'; 62 s quỹ đạo giao nhau đúng 'va chạm'; 70 s phản đối; 78 s dòng thời gian đúng 'trước năm 2033'; 86 s Trái Đất + bình luận; 92 s kết. Khung dài đều có 2–7 lượt vào hoặc chuyển động lặp; không đoạn > 4 s đứng yên. Timeline sẽ thêm nhịp thở và đuôi, khoảng 105 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được từ hình và nhãn: '1 TRIỆU VỆ TINH AI?!' → giấy phép đóng dấu '25/11/2026 — được phép' → tên lửa, vành đai vệ tinh quanh Trái Đất → wifi bị gạch, chip AI 'trung tâm dữ liệu AI trên trời' → Trái Đất vệ tinh thưa 'hiện có khoảng 17.000' → 1 khối vs 60 khối 'gấp gần 60 lần' → dải quỹ đạo 'Starmind, 500–1.000 km' → 'nhà kho đầy máy tính', 'tốn điện, tốn nước' → ngày đêm 'nắng gần như liên tục' → vệ tinh, laser '175 kW' → nhiệt kế 'vũ trụ không lạnh?' → 'chỉ toả nhiệt bằng bức xạ' → tản nhiệt và 4 sân bóng rổ → quỹ đạo giao nhau '10.000 lần' → biển phản đối, 'kế hoạch rác: chưa duyệt' → dòng thời gian 2026–2040 → 'được phép, chưa chắc làm được' → 'Bạn nghĩ sao? Bình luận nhé!' → THEO DÕI. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | manifest.voice_source = scratch: giọng thật VieNeu-TTS (Xuân Vĩnh +2,5 nửa cung) chủ dự án tạo từ bộ giọng, 28 câu × 3 lượt. Kiểm không cần nghe tai: đếm đỉnh âm tiết từng đoạn so với kịch bản (đã tính âm tiết của cách đọc) đạt 0,88–1,08 — không sót câu, không lặp. Chỉ nghe vẫn hiểu mạch: mỗi câu nêu chủ thể (nước Mỹ, SpaceX, trung tâm dữ liệu, mỗi vệ tinh, một nhà thiên văn, giấy phép), số và đơn vị đọc thành chữ, 'trí tuệ nhân tạo' thay cho 'AI'. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (giọng thật): 0 s ảnh bìa làm lại ('1 TRIỆU', 'VỆ TINH AI?!', Trái Đất nhìn từ quỹ đạo, dòng sông ánh sáng vệ tinh, vệ tinh lớn, Khỉ ngạc nhiên, logo, whoosh); 1 s giấy phép trượt lên, chữ '25/11/2026 — được phép', lời bắt đầu; khoảng 3,3 s con dấu tích đóng + pop đúng 'cho phép'; khoảng 3,9 s tên lửa phóng, vành đai vệ tinh bung quanh Trái Đất đúng 'một triệu vệ tinh lên quỹ đạo'. Câu móc là tin gây sốc rồi lật kỳ vọng 'không phải để phát internet'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản; mọi asset (31 SVG + 4 PNG linh vật) đã vẽ thử và ghép đúng ô bằng hình thật trước khi duyệt thiết kế; đã làm vành đai vệ tinh ở ảnh bìa dày và sáng hơn, sửa nửa đêm Trái Đất bị chìm vào nền. Việc còn lại là tinh chỉnh vẽ ở Tool 06. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật (scratch = bản xử lý từ bộ giọng của chủ dự án), tổng 93,2 s, tốc độ trung vị 4,55 âm tiết/giây (đúng mức đã hiệu chỉnh). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint vẫn SẠCH sau khi ước tính lại. Timeline sẽ khoá theo đúng các file này. |
