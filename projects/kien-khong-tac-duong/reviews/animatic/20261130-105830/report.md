# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** kien-khong-tac-duong
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-30T10:58:30+07:00 · **Chốt:** 2026-11-30T10:58:31+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:82195bb2840d` |
| `02_design/storyboard.yaml` | `1fe82a94b24dea5d` |
| `01_script/script.yaml` | `b166510558c58a6e` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 90.867s, tiếng 90.900s, lệch 0.033s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 90.867s, timing 90.900s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 90,9 s dựng theo ước tính qua tờ khung 21 mốc (/tmp/k_am.png, 0,5–89 s), đối chiếu timing.yaml. 23 khung, 0,6–6,6 s mỗi khung. Hình khớp câu đang đọc ở mọi mốc: 3 s phố kẹt + dấu hỏi đúng 'kẹt xe mà chẳng thấy tai nạn'; 7 s đường kiến đúng 'hàng trăm nghìn con kiến'; 11 s bốn thẻ đúng 'bốn bí quyết'; 15 s đường đua đúng 'hai mươi hai chiếc xe'; 19–23 s biển 30 rồi cụm xe dồn đúng 'đứng khựng lại'; 27 s cột xe + đèn phanh đúng 'một cú phanh nhỏ'; 32 s sóng + 'tắc đường ma'; 36 s đồng hồ rơi tiền đúng 'Hà Nội'; 41 s cầu kiến; 46 s cột 80%; 50–60 s thẻ 1, 2, 3 đúng từng bí quyết; 65 s thẻ 4 + ổ gà; 70 s biểu đồ 30%; 75 s hai xe máy; 80 s vòng đua xe xanh; 85 s bốn thẻ + bình luận; 89 s màn kết. Giọng thật sẽ dựng lại và duyệt lại. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: 'VÌ SAO KIẾN KHÔNG KẸT XE?!' → phố kẹt 'kẹt xe… không lý do?' → dòng kiến chạy đều 'kiến: gần như không tắc' → '4 bí quyết' bốn thẻ úp → đường đua 'Nhật Bản, 2008: 22 xe' → 'đi đều 30 km/h' → xe dồn cục '… vẫn đứng khựng!' → đèn phanh bật dần 'một cú phanh nhỏ' → sóng + bóng ma '“tắc đường ma”' → đồng hồ rơi tiền 'Hà Nội: 1,2 tỷ đô la mỗi năm' → cầu kiến '25.000 kiến qua cầu' → cột '80% vẫn chạy', 'gấp đôi con người' → thẻ 1 'không chen, không vượt' → thẻ 2 'tự chia 3 làn' → thẻ 3 'đông quá: chậm và chờ' → thẻ 4 'lấp ổ gà bằng thân mình!' → 'vừa khít từng lỗ' → 'thiếu vá: mồi giảm 30%' → 'giữ khoảng cách đều' → '1 xe chạy đều: hết sóng tắc', 'bạn cũng làm được!' → 'bạn chọn bí quyết nào?' → cảm ơn, THEO DÕI. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | Animatic dựng theo thời lượng ước tính (nguồn lời: estimate), chưa có giọng — mục chỉ nghe chấm lại khi animatic dựng với giọng thật sau vòng giọng đọc. Lời đã kiểm khi duyệt kịch bản: không có từ nước ngoài, số đọc thành chữ, câu ngắn. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (ước tính): 0 s ảnh bìa ('VÌ SAO KIẾN KHÔNG KẸT XE?!', đường kiến trên, phố kẹt dưới, Khỉ thắc mắc, logo, whoosh); 1 s phố kẹt cứng với đèn phanh nhấp nháy, chữ 'kẹt xe… không lý do?'; khoảng 2,8 s dấu hỏi vàng bật + pop đúng 'chẳng thấy tai nạn'. Câu móc chạm trải nghiệm quen thuộc, 5–10 s đối lập kiến, 10–14 s mở bí mật 'bốn bí quyết, cái cuối khó tin'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản (đã sửa 'ba' thành 'bốn bí quyết' cho khớp số ý); mọi asset đã vẽ thử và ghép đúng ô bằng hình thật trước khi duyệt thiết kế; đã sửa kiến quá nhỏ (dòng kiến, ba làn, nối đuôi phóng to), đèn phanh che xe (thu nhỏ), ổ gà tối che kiến (đổi màu ổ gà), xe máy lẫn vào cảnh phố (bỏ nền phố), đường đua quá nhỏ (phóng to). |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính từ âm tiết theo tốc độ kênh đã hiệu chỉnh từ giọng thật (4,56 âm tiết/giây), tổng 90,9 s. Điểm vào theo âm tiết đã đặt theo vị trí từ khoá; design lint SẠCH. Sẽ dựng lại theo giọng thật. |
