# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-29T14:42:17+07:00 · **Chốt:** 2026-11-29T14:42:19+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:fe7ade47dab6` |
| `02_design/storyboard.yaml` | `74297b65405e8f36` |
| `01_script/script.yaml` | `6bb041854d187688` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 102.133s, tiếng 102.167s, lệch 0.034s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 102.133s, timing 102.167s, lệch 0.034s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 102,2 s dựng trên giọng thật (vieneu-mac) qua tờ khung (/tmp/mb3/am.png, các mốc 2–100 s), đối chiếu timing.yaml. 27 khung, 0,6–5,8 s mỗi khung. Hình khớp câu đang đọc ở mọi mốc: 6 s '400 tấn' + khối ô tô + 'bằng hơn 300 ô tô' đúng câu đầu; 37 s 'trên thấp, dưới cao' đúng câu áp suất; 44–49 s dấu X rồi chấm thực tế đúng 'không hề gặp lại… tới mép sau sớm hơn'; 60 s phép tính đúng 'gần bốn triệu niu tơn'; 74 s đồ thị đúng 'bình phương tốc độ'; 90 s động cơ đúng 'không thể nhấc máy bay lên'. Khung dài đều có 2–5 lượt vào hoặc chuyển động lặp; không đoạn > 4 s đứng yên. Timeline sẽ thêm nhịp thở và đuôi, khoảng 110 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được từ hình và nhãn:<br>- máy bay '400 tấn' cạnh khối 300 ô tô 'bằng hơn 300 ô tô' → máy bay bay lên 'Vì sao?' → mũi tên nâng có dấu hỏi = sức nặng 'cần 4 triệu N';<br>- ô tô với bàn tay → 'tay nghiêng, bị đẩy lên' → 'cánh cong, chếch lên' → dòng khí bẻ xuống;<br>- thuyền 'đẩy ra sau, tiến tới' → 'lực nâng';<br>- 'trên thấp, dưới cao' → 'hiểu lầm: gặp nhau ở mép sau?' → dấu X, 'khí trên tới mép sau trước' → 'chỉ chênh 7%' → '1 m² × 700 kg' → '7% × 525 m² = gần 4 triệu N' cân bằng → 'hai cách nhìn, một lực';<br>- 'Còn tốc độ?' → '30/90 km/h, nhanh x3, nâng x9' → 'lực nâng theo tốc độ²' → 'gần 300 km/h' → 'cánh tà';<br>- 'lực đẩy chưa tới 1/3' → 'động cơ chỉ đẩy tới' (mũi đẩy ngang, mũi nâng từ cánh) → 'Tốc độ + cánh = bay!' → kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | manifest.voice_source = scratch: giọng thật VieNeu-TTS (Xuân Vĩnh +2,5 nửa cung) chủ dự án tạo từ bộ giọng mới, 32 câu × 3 lượt. Kiểm không cần nghe tai: đếm đỉnh âm tiết từng đoạn so với kịch bản đạt 0,81–1,06 (không sót câu, không lặp), độ lệch cao độ cả bài 1,47 nửa cung. Chỉ nghe vẫn hiểu mạch: mỗi câu nêu chủ thể (máy bay, bàn tay, cánh, mái chèo, khí trên cánh, động cơ), số đọc thành chữ. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (giọng thật):<br>- 0 s: ảnh bìa (câu hỏi, máy bay ngóc mũi, Khỉ, whoosh);<br>- 1 s: đường băng, máy bay đứng, câu đầu bắt đầu;<br>- khoảng 3,6 s: '400 tấn' bật + pop đúng 'bốn trăm tấn'; 3,9 s khối 300 ô tô mọc; 4,0 s nhãn 'bằng hơn 300 ô tô';<br>- khoảng 6,1 s: máy bay ngóc mũi + 'Vì sao?'.<br>Câu móc so sánh quy mô (nặng bằng hơn 300 ô tô) rồi nghịch lý 'Vậy mà nó vẫn bay được', theo cách đặt vấn đề của video mẫu chủ dự án gửi. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch theo dàn ý chủ dự án (so sánh ô tô, chênh áp + định luật III, hiểu lầm mép sau, vì sao cần tốc độ, cánh tà) đã thành hình. Mọi asset đã vẽ thử bằng SVG và ghép đúng ô, gồm 4 hình mới (khối ô tô, đường hiểu lầm, dấu X, chấm thực tế). Việc còn lại là tinh chỉnh vẽ ở Tool 06. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật (scratch = bản xử lý từ bộ giọng của chủ dự án), tốc độ trung vị 4,55 âm tiết/giây, đã ghi vào hồ sơ kênh. Điểm vào theo âm tiết đã khớp lời (xem C01). Timeline sẽ khoá theo đúng các file này. |
