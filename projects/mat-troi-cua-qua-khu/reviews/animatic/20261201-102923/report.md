# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** mat-troi-cua-qua-khu
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-01T10:29:23+07:00 · **Chốt:** 2026-12-01T10:29:24+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:cf6a1a58a788` |
| `02_design/storyboard.yaml` | `7730d2dfac033f92` |
| `01_script/script.yaml` | `99b48136c0b0648b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 108.000s, tiếng 108.000s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 108.000s, timing 108.000s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 108,0 s (dựng lại sau khi đổi câu S02-02 thành ‘đủ chạy quanh Trái Đất bảy vòng rưỡi’) (nguồn lời: ước tính theo âm tiết, 4,48 âm tiết/giây) qua tờ khung mỗi 4 s (/tmp/m_am.png, 1–105 s), đối chiếu timing.yaml. 31 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s đồi chiều 'chưa từng thấy'; 5 s đồng hồ 'Mặt Trời của 8 phút trước'; 9 s 'hơi ấm: hàng chục nghìn năm' + Khỉ; 13 s vũ trụ '150 triệu km'; 17 s phép chia; 21 s 'biến mất: vẫn sáng 8 phút'; 25 s quỹ đạo 'vẫn quay thêm 8 phút'; 29 s vòng sóng 'lực hút đi nhanh bằng ánh sáng'; 33 s 'LIGO, 2017'; 37 s mặt cắt lõi; 41–45 s zíc zắc 'chưa tới 1 mm đã va'; 49 s đám đông; 53 s 'đi thẳng: 2 giây' / '170.000 năm'; 57 s trục thời gian 'cũ hơn cả chữ viết'; 61 s dấu hỏi; 65 s tia neutrino; 69 s 'vài giây + 8 phút'; 73 s bàn tay '100 tỉ hạt'; 77 s núi 'Borexino, Nature 2014'; 81 s hai cột; 85 s hoàng hôn; 89–93 s khúc xạ; 97 s 'đừng nhìn thẳng'; 101 s Mặt Trăng; 105 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: ảnh bìa 'BẠN CHƯA TỪNG THẤY MẶT TRỜI CỦA HIỆN TẠI' → 'chưa từng thấy' → 'Mặt Trời của 8 phút trước' → 'hơi ấm: hàng chục nghìn năm' → '150 triệu km', '300.000 km mỗi giây', '= 8 phút 20 giây' → 'biến mất: vẫn sáng 8 phút', 'vẫn quay thêm 8 phút', 'lực hút đi nhanh bằng ánh sáng', 'LIGO, 2017' → 'chặng cuối', 'lõi: 15 triệu độ', 'chưa tới 1 mm đã va', 'chen giữa đám đông', 'đi thẳng: 2 giây / vòng: 170.000 năm', 'cũ hơn cả chữ viết' → 'thấy Mặt Trời hiện tại?', 'hạt ma: neutrino', 'xuyên qua mọi thứ', '100 tỉ hạt qua móng tay', 'Borexino, Nature 2014', 'hôm nay = 100.000 năm trước' → 'lúc hoàng hôn', 'thật ra đã lặn', 'không khí bẻ cong', 'đừng nhìn thẳng Mặt Trời' → 'nhìn về quá khứ', 'Mặt Trăng: bao lâu trước?' → 'Cảm ơn bạn đã xem!'. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng 30 đoạn sẽ gửi chủ dự án — điểm dừng 1). Chỉ nghe kịch bản vẫn hiểu mạch: mỗi câu có chủ thể (bạn, Mặt Trời, ánh sáng, Trái Đất, các nhà khoa học, neutrino, không khí), số đọc thành chữ, tên nước ngoài duy nhất 'neutrino' có cách đọc. Sẽ duyệt lại cổng này trên giọng thật trước timeline. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): 0 s ảnh bìa (chữ vẽ sẵn, bạn nhỏ vẫy Mặt Trời, đồng hồ, Khỉ thắc mắc, logo) + whoosh; 1 s đồi chiều và câu đầu 'Bạn chưa bao giờ nhìn thấy Mặt Trời của hiện tại.' bắt đầu ngay + whoosh; 3,5 s đồng hồ bật 'của tám phút trước'. Móc là khẳng định gây sốc về chính người xem, rồi một tầng bất ngờ nữa ở 6,5 s ('hàng chục nghìn năm'). |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản; mọi asset (8 cảnh, 20 sơ đồ/icon) đã vẽ thử và ghép đúng ô bằng hình thật; sơ đồ phóng to hết bề rộng vùng an toàn, xuống tới y khoảng 68–70 %. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (tổng 108,0 s, 4,48 âm tiết/giây theo hồ sơ kênh, hiệu chỉnh từ giọng thật video trước). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint SẠCH. Timeline chưa khoá: sẽ dựng lại animatic trên giọng thật rồi duyệt lại trước khi khoá. |
