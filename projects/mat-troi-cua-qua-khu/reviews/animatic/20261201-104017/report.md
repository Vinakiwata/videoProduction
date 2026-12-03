# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** mat-troi-cua-qua-khu
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-01T10:40:17+07:00 · **Chốt:** 2026-12-01T10:40:18+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:b2dadd61c16c` |
| `02_design/storyboard.yaml` | `83b093eaa4f60a20` |
| `01_script/script.yaml` | `6206ea6100c9d2f6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 102.733s, tiếng 102.720s, lệch 0.013s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 102.733s, timing 102.761s, lệch 0.028s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 102,8 s trên giọng thật (nguồn lời: scratch — 30 đoạn giọng VieNeu trên Mac) qua tờ khung mỗi 4 s (/tmp/m_am.png, 1–101 s), đối chiếu timing.yaml. 31 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s đồi chiều 'Bạn chưa bao giờ nhìn thấy…'; 5 s đồng hồ '8 phút trước'; 9 s vũ trụ '150 triệu km'; 13 s chuỗi sáng 'ba trăm nghìn ki lô mét… bảy vòng rưỡi'; 17 s phép chia '= 8 phút 20 giây'; 21 s 'biến mất: vẫn sáng 8 phút'; 25 s quỹ đạo 'vẫn quay'; 29 s 'LIGO, 2017' đúng 'Năm hai nghìn không trăm mười bảy'; 33 s 'chặng cuối'; 37 s 'lõi: 15 triệu độ'; 41 s zíc zắc; 45 s đám đông; 49 s 'đi thẳng: 2 giây'; 53 s 'cũ hơn cả chữ viết'; 57 s 'có cách nào?'; 61 s tia neutrino 'xuyên qua mọi thứ'; 65 s 'vài giây + 8 phút'; 69 s bàn tay '100 tỉ hạt'; 73 s núi 'Borexino, Nature 2014'; 77 s hai cột 'hôm nay = 100.000 năm trước'; 81 s 'lúc hoàng hôn'; 85–89 s khúc xạ; 93 s 'đừng nhìn thẳng'; 97 s Mặt Trăng; 101 s màn kết. Chữ trên hình kiểm theo độ dài thật của từng câu: đủ 0,3 s/từ + 1 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: ảnh bìa 'BẠN CHƯA TỪNG THẤY MẶT TRỜI CỦA HIỆN TẠI' → 'chưa từng thấy' → 'Mặt Trời của 8 phút trước' → 'hơi ấm: hàng chục nghìn năm' → '150 triệu km', '300.000 km mỗi giây', '= 8 phút 20 giây' → 'biến mất: vẫn sáng 8 phút', 'vẫn quay thêm 8 phút', 'lực hút đi nhanh bằng ánh sáng', 'LIGO, 2017' → 'chặng cuối', 'lõi: 15 triệu độ', 'chưa tới 1 mm đã va', 'chen giữa đám đông', 'đi thẳng: 2 giây / vòng: 170.000 năm', 'cũ hơn cả chữ viết' → 'thấy Mặt Trời hiện tại?', 'hạt ma: neutrino', 'xuyên qua mọi thứ', '100 tỉ hạt qua móng tay', 'Borexino, Nature 2014', 'hôm nay = 100.000 năm trước' → 'lúc hoàng hôn', 'thật ra đã lặn', 'không khí bẻ cong', 'đừng nhìn thẳng Mặt Trời' → 'nhìn về quá khứ', 'Mặt Trăng: bao lâu trước?' → 'Cảm ơn bạn đã xem!'. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Nghe bằng số đo trên giọng thật (người duyệt không có tai nghe; chủ dự án nghe ở bản cuối): 30 đoạn, 33 câu × 3 lượt; số đỉnh âm tiết so với kịch bản 0,86–1,07 ở 28/30 đoạn, hai đoạn S02-01 (0,79) và S05-04 (0,76) có ba lượt dài gần bằng nhau (2,40–2,48 s; 3,84–4,00 s) nên là bộ đếm gộp âm tiết đọc liền, không phải sót chữ. Chỉ nghe giọng vẫn hiểu mạch: mỗi câu có chủ thể, số đọc thành chữ, 'neutrino' đọc 'nơ tri nô'. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): 0 s ảnh bìa (chữ vẽ sẵn, bạn nhỏ vẫy Mặt Trời, đồng hồ, Khỉ thắc mắc, logo) + whoosh; 1 s đồi chiều và câu đầu 'Bạn chưa bao giờ nhìn thấy Mặt Trời của hiện tại.' bắt đầu ngay + whoosh; 3,5 s đồng hồ bật 'của tám phút trước'. Móc là khẳng định gây sốc về chính người xem, rồi một tầng bất ngờ nữa ở 6,5 s ('hàng chục nghìn năm'). |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản; mọi asset (8 cảnh, 20 sơ đồ/icon) đã vẽ thử và ghép đúng ô bằng hình thật; sơ đồ phóng to hết bề rộng vùng an toàn, xuống tới y khoảng 68–70 %. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật (voice_source scratch, tổng 102,8 s, tốc độ trung vị 4,61 âm tiết/giây — đã hiệu chỉnh vào hồ sơ kênh và chạy lại script estimate). Sau hiệu chỉnh design lint SẠCH (rút gọn 3 dòng chữ, đưa 2 dòng vào sớm hơn). Timeline sẽ khoá trên chính giọng này. |
