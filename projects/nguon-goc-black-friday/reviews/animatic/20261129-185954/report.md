# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** nguon-goc-black-friday
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-29T18:59:54+07:00 · **Chốt:** 2026-11-29T18:59:55+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:9d982c97cae4` |
| `02_design/storyboard.yaml` | `e521127bee0b3335` |
| `01_script/script.yaml` | `0fcf554b4f916a19` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 99.133s, tiếng 99.177s, lệch 0.044s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 99.133s, timing 99.177s, lệch 0.044s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 99,2 s dựng trên giọng thật (vieneu-mac) qua tờ khung (/tmp/bf/am2.png, các mốc 3–95 s), đối chiếu timing.yaml. 25 khung, 0,6–6,0 s mỗi khung. Hình khớp câu đang đọc ở mọi mốc: 3 s nhãn 'Black Friday = Thứ Sáu Đen' đúng câu đầu; 8 s lịch đen dưới mây đúng 'màu đen thường gắn với xui xẻo'; 20 s ô tháng cuối đen đúng 'chuyển sang có lãi'; 26 s dòng thời gian 1961/1981 đúng 'ghi lại sớm nhất… năm 1981'; 33 s lịch cũ đúng '24 tháng 9 năm 1869'; 41 s giá sụp đúng 'Giá sụp'; 48 s bản đồ Philadelphia; 56 s bóng bầu dục và phố đúng 'trận bóng bầu dục'; 62 s cảnh sát và ba biểu tượng; 70 s băng rôn 'Big Friday'; 78 s chấm lan khắp bản đồ; 86 s X tin đồn đúng 'Điều này cũng sai'; 95 s tóm lại. Khung dài đều có 3–8 lượt vào hoặc chuyển động lặp; không đoạn > 4 s đứng yên. Timeline sẽ thêm nhịp thở và đuôi, khoảng 110 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được từ hình và nhãn: phố giảm giá 'Black Friday = Thứ Sáu Đen' → mây đen, lịch đen 'Sao lại "đen"?' → sổ sách 'lỗ = đỏ, lãi = đen' → 'từ đỏ sang đen' → dòng thời gian '1961: đã có tên' / '1981: sổ sách' → mây sét 'đen = tai hoạ' → lịch cũ 'Thứ Sáu 24/9/1869' → vàng, giá lên rồi sụp 163/133 → bản đồ 'Philadelphia' → lịch tháng 11 'ngày sau Lễ Tạ ơn' → phố kẹt xe, chật người → cảnh sát và ba biểu tượng → lịch đen 'Black Friday = ngày tồi tệ' → 'Big Friday' bị gạch → sổ sách có nơ 'một câu chuyện đẹp hơn' → lan khắp bản đồ, địa cầu → tin đồn bị gạch, '1865 / 1960, cách nhau gần 100 năm' → 'đen vì kẹt xe, không vì tiền lãi' → kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | manifest.voice_source = scratch: giọng thật VieNeu-TTS (Xuân Vĩnh +2,5 nửa cung) chủ dự án tạo từ bộ giọng, 29 câu × 3 lượt. Kiểm không cần nghe tai: đếm đỉnh âm tiết từng đoạn so với kịch bản đạt 0,88–1,07 với đoạn không có từ nước ngoài; S04-01 (1,10) và S04-05 (1,18) cao hơn đúng bằng số âm tiết thêm do cách đọc 'phi la đen phi a', 'bờ lách phờ rai đây' — không sót câu, không lặp. Chỉ nghe vẫn hiểu mạch: mỗi câu nêu chủ thể (cửa hàng, chính phủ, cảnh sát, chủ cửa hàng), mốc năm đọc thành chữ, tên tiếng Anh có nghĩa tiếng Việt đi kèm ('Thứ Sáu Đen', 'Thứ Sáu Lớn'). |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (giọng thật): 0 s ảnh bìa (câu hỏi 'Vì sao gọi là Thứ Sáu ĐEN?', tờ lịch đen, Khỉ, whoosh); 1 s phố mua sắm, lời bắt đầu, túi đồ trồi lên khoảng 2 s; khoảng 2,7 s nhãn % đỏ bật + pop đúng 'giảm giá Black Friday' và chữ 'Black Friday = Thứ Sáu Đen'; khoảng 6 s mây đen kéo tới, lịch đen bật. Câu móc là nghịch lý 'ngày mua sắm vui vẻ lại mang cái tên đáng sợ'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 7 cảnh đúng kịch bản đã duyệt; mọi asset (37 SVG + 4 PNG linh vật) đã vẽ thử và ghép đúng ô bằng hình thật trước khi duyệt thiết kế, đã phóng to các khung sơ đồ còn trống (thanh năm, mây sét, lịch tháng, biểu tượng). Việc còn lại là tinh chỉnh vẽ ở Tool 06. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật (scratch = bản xử lý từ bộ giọng của chủ dự án), tổng 99,2 s, tốc độ trung vị 4,55 âm tiết/giây (bằng mức đã hiệu chỉnh). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint vẫn SẠCH sau khi ước tính lại. Timeline sẽ khoá theo đúng các file này. |
