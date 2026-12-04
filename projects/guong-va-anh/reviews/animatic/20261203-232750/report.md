# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** guong-va-anh
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-03T23:27:50+07:00 · **Chốt:** 2026-12-03T23:27:52+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:30e4e0d9fd8f` |
| `02_design/storyboard.yaml` | `b4cf25d4c9673f39` |
| `01_script/script.yaml` | `6ef77a96877c616c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 109.800s, tiếng 109.864s, lệch 0.064s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 109.800s, timing 109.864s, lệch 0.064s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 109,9 s dựng trên giọng thật (nguồn lời: scratch = 24 đoạn vieneu-mac đã xử lý) qua tờ khung mỗi 4 s (/tmp/gv_atc2.png), đối chiếu timing.yaml. 35 khung, ngắn nhất S02-01-a 1,9 s ('gương lật!', 2 từ), dài nhất S05-02-b 5,3 s (ba nhãn vào lần lượt, chấm dò chạy) và S06-01-a 5,1 s. Hình khớp câu đang đọc: 1 s gương 'khá ổn'; 3,2 s cắt sang tấm ảnh đúng 'Nhưng nhìn tấm ảnh'; 6,5 s 'đâu là mặt thật?'; 8,7 s '3 lý do!'; 11,0 s 'gương lật!'; 12,9 s giơ tay phải; 16,3 s 'không ai đối xứng'; 20,9 s bốn vòng khoanh, 23,8 s cắt sang mặt lật ở 'tất cả đều đổi bên'; 26,1 s người khác/máy ảnh; 29,0 s câu nhử 'lật thôi, sao lạ?'; 31,4 s não thích cái quen, 33,6 s lịch; 36,6 s thí nghiệm 1977, 39,2 s 'ảnh thật hay ảnh lật?'; 43,0 s kết quả + Khỉ; 48,6 s 'chiếc điện thoại'; 51,1 s 30 cm, 53,9 s tia; 57,4 s nghiên cứu 2018, 60,6 s thước đo 30%; 64,6 s để xa; 68,0 s xem trước, 71,6 s ảnh lưu lật; 76,5 s lý do 3; 80,1 s thí nghiệm 2008, 83,4 s dãy mặt; 88,6 s chọn bản đẹp + Khỉ; 92,7 s 'không phải bạn xấu đi', 95,2 s ba bạn; 98,4 s lật ảnh; 103,5 s bình luận; 106,9 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được và có câu nhử bằng chữ: 'gương: khá ổn' → 'nhìn ảnh: hơi lạ?' → 'đâu là mặt thật?' + '3 lý do!' → gương lật, giơ tay, không ai đối xứng, chi tiết lệch đổi bên → 'lật thôi, sao lạ?' (câu nhử) → não thích cái quen, thí nghiệm 1977 → '2. chiếc điện thoại', 30 cm, mũi rộng hơn khoảng 30%, để xa rồi phóng to, ảnh lưu bị lật → '3. bạn nhớ sai mặt mình' → thí nghiệm 2008 → 'không phải bạn xấu đi' → thử lật ảnh → 'gương hay ảnh?' → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Giọng thật đã có (vieneu-mac, Xuân Vĩnh +2,5 nửa cung, 3 lượt mỗi câu, 109,9 s, trung vị 4,5 âm tiết/giây, độ trải cao độ 1,2 nửa cung). Đếm đỉnh âm tiết từng đoạn so với kịch bản: 21/24 đoạn tỉ lệ 0,85–1,05; S02-01 0,88; S03-01 0,73 và S03-05 0,83 nhưng tốc độ bình thường (2,38 s ở 4,62 âm tiết/giây; 2,48 s ở 4,84) — các âm nối liền ('lật thôi', 'sao lại', 'hay nhìn thấy') gộp đỉnh, không thiếu chữ. Chỉ nghe vẫn hiểu mạch; số đọc thành chữ. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (giọng thật): 0 s ảnh bìa (chữ 'GƯƠNG HAY ẢNH: / ĐÂU LÀ MẶT THẬT?' vẽ sẵn trong vùng an toàn, gương có bạn nhỏ lật và tấm ảnh chiều thật, mũi tên nối, Khỉ thắc mắc, logo) + whoosh; 1 s cảnh gương 'Soi gương, bạn thấy mình khá ổn' + whoosh; 3,2 s cắt sang tấm ảnh đúng lúc 'Nhưng nhìn tấm ảnh bạn bè chụp'; 6,5 s câu hỏi 'Vậy đâu mới là gương mặt thật?' và lời hứa 'lý do thứ ba khá bất ngờ'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản đã duyệt (móc → gương lật → vì sao thích bản gương → điện thoại → lý do bất ngờ → kết); mọi asset đã vẽ thật và ghép đúng ô (design ĐẠT); cảnh mặt lớn với trục và vòng khoanh, tay cầm điện thoại đã xem riêng ở cỡ lớn và sửa (trục thành hai nửa bầu dục ôm mặt; bàn tay có ngón ôm cạnh máy). |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật (scratch_voice), tổng 109,9 s trong ±15% của 110 s; script estimate lại ở 4,5 âm tiết/giây (110,0 s), design lint SẠCH với thời lượng mới. Timeline sẽ thêm nhịp thở 0,4 s/0,8 s. |
