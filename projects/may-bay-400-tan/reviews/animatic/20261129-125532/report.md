# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-29T12:55:32+07:00 · **Chốt:** 2026-11-29T12:55:33+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:8811f08e330d` |
| `02_design/storyboard.yaml` | `4486c51704ddb538` |
| `01_script/script.yaml` | `1bc75f074e2148a0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 49.267s, tiếng 49.258s, lệch 0.009s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 49.267s, timing 49.274s, lệch 0.007s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Animatic dựng lại theo giọng thật (scratch, 49,3 s). Khung dài nhất S05-02-a 5,1 s (41,15–46,23 s): 3 lượt vào và Khỉ bob. Các khung khác 2,8–4,2 s (S01-01-a 2,85 s, S01-01-b 2,15 s, S02-01-a 3,93 s, S02-02-a 2,76 s, S02-03-a 4,09 s, S03-01-a 4,18 s, S03-02-a 3,73 s, S04-01-a 3,79 s, S04-02-a 4,06 s, S04-03-a 4,06 s, S05-01-a 3,95 s). Không đoạn > 4 giây không có thay đổi thị giác, không có 3 phần tử dồn liền nhau. Timeline sẽ thêm nhịp thở và đuôi 1 giây → ~56 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được từ hình và nhãn từ khoá: - máy bay + '400 tấn' trên đường băng → máy bay bay lên + 'Vì sao vậy?'; - mặt cắt cánh 'cánh cong, chếch lên' → dòng khí bị bẻ xuống, mũi tên xuống → mũi tên 'lực nâng' lên; - 'áp suất thấp/cao' → mũi tên ép lên, 'cùng một lực nâng'; - cột 'tốc độ x1/x2' với mũi tên 1/4 → máy bay chạy đà + 'gần 300 km/h'; - máy bay nhìn trên 'cánh hơn 500 m²' + ô tạ '1 m² gánh 700 kg' → động cơ + mũi tên đẩy tới; - bốn lực 'Cánh + tốc độ = bay!' → màn kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Có giọng thật 12/12 đoạn (VieNeu-TTS Xuân Vĩnh, chạy trên máy chủ dự án). Lời tự đủ nghĩa, không câu nào dựa vào 'cái này, chỗ kia': mỗi câu nêu chủ thể ('một chiếc máy bay chở khách cỡ lớn', 'cánh', 'không khí trên cánh', 'chênh lệch áp suất', 'lực nâng', 'máy bay', 'động cơ'). Câu tóm S05-02 nêu lại đủ ba điều kiện. Đếm đỉnh năng lượng âm tiết trong từng đoạn cho 0,88–1,06 lần số âm tiết kịch bản, cùng dải với video trước chủ dự án đã nghe duyệt (0,86–1,07), nên không có dấu hiệu đọc sót. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung mỗi giây 0–5: - 0 s: ảnh bìa — câu hỏi ba dòng, máy bay ngóc mũi, Khỉ thắc mắc, tiếng whoosh. - 1 s: chuyển mờ sang đường băng, máy bay lăn vào từ trái. - 2–3 s: máy bay trên đường băng, số '400 tấn' bật lên (≈ 3,0 s). - 4 s: cắt sang máy bay ngóc mũi bay lên, 'Vì sao vậy?'. - 5 s: Khỉ thắc mắc bật. 4 thay đổi lớn trong 5 giây. Câu móc là nghịch lý 'nặng tới bốn trăm tấn… vậy mà nó vẫn bay lên được'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: thứ tự ý, bố cục và điểm rơi ổn trên animatic dựng theo giọng thật; enter.at theo âm tiết vẫn khớp vì tốc độ thật gần ước tính (lệch tổng 0,4%). Chi tiết còn lại thuộc Tool 06 (hình nháp đã vẽ và ghép thử). |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng nháp thật cho cả 12 đoạn (manifest voice_source = scratch, chép từ 04_voice sau voice synth). Tổng 49,3 s, khớp ước tính 49,1 s (lệch +0,4%), tốc độ trung vị 4,32 âm tiết/giây (đã voice calibrate --apply). |
