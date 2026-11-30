# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** kien-khong-tac-duong
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-30T11:14:57+07:00 · **Chốt:** 2026-11-30T11:14:59+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:7b2a8be8690e` |
| `02_design/storyboard.yaml` | `a2b8d256c59e7757` |
| `01_script/script.yaml` | `758c2422a46bc2c4` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 97.600s, tiếng 97.600s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 97.600s, timing 97.600s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 97,6 s dựng theo ước tính (bản làm sâu) qua tờ khung 22 mốc (/tmp/k_am2.png, 0,5–96 s), đối chiếu timing.yaml. 25 khung, 0,6–4,6 s mỗi khung. Hình khớp câu đang đọc: 3 s phố kẹt + dấu hỏi; 7 s đường kiến; 12 s '4 luật của kiến' đúng 'bí mật… ở luật chơi'; 16–24 s đường đua, biển 30, cụm xe dồn 'đứng khựng lại'; 28 s cột xe + đồng hồ bấm giờ 'chậm một nhịp'; 33 s sóng 'sóng ngược: 15 km/h'; 37 s kính lúp 'không ai có lỗi'; 41–46 s cầu kiến rồi cột 80%; 51 s thẻ 1 'không ích kỷ'; 56 s thẻ 2 ba làn 'không cần chỉ huy'; 62 s chuyển sang đèn điều tiết; 67 s thẻ 4 ổ gà; 72 s ba ổ gà; 77 s 'nhường một chút'; 82 s hai xe máy; 87 s vòng đua xe xanh; 92 s bốn thẻ 'bạn chọn luật nào?'; 96 s màn kết. Hai mốc 41 s và 62 s rơi đúng đầu khung mới (đang mờ vào). Giọng thật sẽ dựng lại và duyệt lại. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: 'VÌ SAO KIẾN KHÔNG KẸT XE?!' → phố kẹt 'kẹt xe… không lý do?' → dòng kiến 'kiến: gần như không tắc' → '4 luật của kiến' → đường đua 'Nhật Bản, 2008: 22 xe' → 'đi đều 30 km/h' → '… vẫn đứng khựng!' → đồng hồ bấm giờ 'chậm một nhịp', đèn phanh to dần 'phanh mạnh hơn' → sóng 'sóng ngược: 15 km/h', '“tắc đường ma”' → kính lúp 'không ai có lỗi', 'cái tắc tự sinh ra' → cầu kiến → '80% vẫn chạy', 'gấp đôi con người' → '1. không ích kỷ' → '2. tự chia 3 làn', 'không cần chỉ huy' → '3. đông quá thì chờ' → 'đèn điều tiết cao tốc', 'từng xe nhập làn' → '4. lấp ổ gà bằng thân mình!' → 'vừa khít từng lỗ' → 'thiếu vá: mồi giảm 30%' → 'nhường một chút, cả đàn nhanh hơn' → 'giữ khoảng cách đều' → '1 xe chạy đều: hết sóng tắc', 'bạn cũng làm được!' → 'bạn chọn luật nào?' → cảm ơn, THEO DÕI. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | Animatic dựng theo thời lượng ước tính (nguồn lời: estimate), chưa có giọng — mục chỉ nghe chấm lại khi animatic dựng với giọng thật sau vòng giọng đọc. Lời đã kiểm khi duyệt kịch bản: không có từ nước ngoài, số đọc thành chữ, câu ngắn. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (ước tính): 0 s ảnh bìa ('VÌ SAO KIẾN KHÔNG KẸT XE?!', đường kiến trên, phố kẹt dưới, Khỉ thắc mắc, logo, whoosh); 1 s phố kẹt cứng với đèn phanh nhấp nháy, chữ 'kẹt xe… không lý do?'; khoảng 2,8 s dấu hỏi vàng bật + pop đúng 'chẳng thấy tai nạn'. Câu móc chạm trải nghiệm quen thuộc, 5–10 s đối lập kiến, 10–15 s câu chiều sâu 'bí mật không nằm ở trí khôn, mà ở luật chơi' và mở vòng lặp 'luật cuối cùng nghe thì khó tin'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản bản làm sâu (cơ chế phản ứng, sóng ngược, không ai có lỗi, quy tắc rẽ, đèn điều tiết, bài học nhường); mọi asset (kể cả 3 hình mới: đồng hồ bấm giờ, kính lúp, đèn điều tiết lối vào cao tốc) đã vẽ thử và ghép đúng ô bằng hình thật trước khi duyệt thiết kế; đã sửa kiến quá nhỏ, đèn phanh che xe, ổ gà tối che kiến, xe máy lẫn cảnh phố, đường đua nhỏ. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính từ âm tiết theo tốc độ kênh đã hiệu chỉnh từ giọng thật (4,56 âm tiết/giây), tổng 97,6 s. Điểm vào theo âm tiết đã đặt theo vị trí từ khoá; design lint SẠCH. Sẽ dựng lại theo giọng thật. |
