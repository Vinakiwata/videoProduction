# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** kien-khong-tac-duong
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-30T11:43:11+07:00 · **Chốt:** 2026-11-30T11:43:12+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:4363345f1402` |
| `02_design/storyboard.yaml` | `01b3f3c4d0021ebc` |
| `01_script/script.yaml` | `f05b4501cc4158ab` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 100.733s, tiếng 100.776s, lệch 0.043s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 100.733s, timing 100.776s, lệch 0.043s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 100,8 s dựng trên giọng thật (vieneu-mac) qua tờ khung 22 mốc (/tmp/k_am3.png, 0,5–97 s), đối chiếu timing.yaml. 25 khung, 0,6–6,4 s mỗi khung. Hình khớp câu đang đọc ở mọi mốc: 3 s phố kẹt + dấu hỏi đúng 'chẳng thấy tai nạn'; 7 s đường kiến; 12 s '4 luật của kiến' đúng 'Kiến có bốn luật'; 16 s đường đua 'hai mươi hai chiếc'; 20 s 'đi đều 30 km/h'; 24 s cụm xe dồn 'đứng khựng lại'; 28 s cột xe + đồng hồ bấm giờ 'thời gian phản ứng'; 33 s 'sóng ngược: 15 km/h'; 37–41 s kính lúp 'không ai có lỗi', 'cái tắc tự sinh ra'; 46 s cột 80%; 51 s thẻ 1; 56 s thẻ 2 ba làn; 62 s thẻ 3 'chờ khi đông', đèn điều tiết vào đúng câu thứ hai; 67 s thẻ 4 ổ gà; 72 s ba ổ gà; 77 s biểu đồ 30%; 82 s 'nhường một chút, cả đàn nhanh hơn'; 87–92 s vòng đua xe xanh 'bạn cũng làm được!'; 97 s bốn thẻ + Khỉ vui. Timeline sẽ thêm nhịp thở và đuôi, khoảng 110 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: 'VÌ SAO KIẾN KHÔNG KẸT XE?!' → phố kẹt 'kẹt xe… không lý do?' → dòng kiến 'kiến: gần như không tắc' → '4 luật của kiến' → đường đua 'Nhật Bản, 2008: 22 xe' → 'đi đều 30 km/h' → '… vẫn đứng khựng!' → đồng hồ bấm giờ 'chậm một nhịp', 'phanh mạnh hơn' → 'sóng ngược: 15 km/h', '“tắc đường ma”' → kính lúp 'không ai có lỗi', 'cái tắc tự sinh ra' → cầu kiến → '80% vẫn chạy', 'gấp đôi con người' → '1. không ích kỷ' → '2. tự chia 3 làn', 'không cần chỉ huy' → '3. đông quá thì chờ' → 'đèn điều tiết cao tốc' → '4. lấp ổ gà bằng thân mình!' → 'vừa khít từng lỗ' → 'thiếu vá: mồi giảm 30%' → 'nhường một chút, cả đàn nhanh hơn' → 'giữ khoảng cách đều' → '1 xe chạy đều: hết sóng tắc', 'bạn cũng làm được!' → 'bạn chọn luật nào?' → cảm ơn, THEO DÕI. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | manifest.voice_source = scratch: giọng thật VieNeu-TTS (Xuân Vĩnh +2,5 nửa cung) chủ dự án tạo từ bộ giọng, 32 câu × 3 lượt. Kiểm không cần nghe tai: đếm đỉnh âm tiết từng đoạn so với kịch bản đạt 0,86–1,05 — không sót câu, không lặp. Chỉ nghe vẫn hiểu mạch: mỗi câu có chủ thể (bạn, kiến, các nhà khoa học, thủ phạm, cú phanh, luật thứ…), số đọc thành chữ, không từ nước ngoài. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (giọng thật): 0 s ảnh bìa ('VÌ SAO KIẾN KHÔNG KẸT XE?!', đường kiến trên, phố kẹt dưới, Khỉ thắc mắc, logo, whoosh); 1 s phố kẹt cứng, đèn phanh nhấp nháy, 'kẹt xe… không lý do?' và lời bắt đầu ngay; khoảng 2,7 s dấu hỏi vàng bật + pop đúng 'chẳng thấy tai nạn'; 4,7 s sang dòng kiến chạy đều đúng 'Trong khi đó'. Móc chạm trải nghiệm quen thuộc, 9,6–14,9 s câu chiều sâu 'bí mật… ở luật chơi' và mở vòng lặp 'luật cuối khó tin'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản bản làm sâu; mọi asset đã vẽ thử và ghép đúng ô bằng hình thật trước khi duyệt thiết kế; đã sửa kiến quá nhỏ, đèn phanh che xe, ổ gà tối che kiến, xe máy lẫn cảnh phố, đường đua nhỏ; đã thêm đồng hồ bấm giờ, kính lúp, đèn điều tiết cho phần làm sâu. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật (scratch = bản xử lý từ bộ giọng của chủ dự án), tổng 100,8 s, tốc độ trung vị 4,33 âm tiết/giây (đã hiệu chỉnh vào hồ sơ kênh). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint SẠCH sau khi ước tính lại. Timeline sẽ khoá theo đúng các file này. |
