# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-29T12:25:22+07:00 · **Chốt:** 2026-11-29T12:25:30+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:7ebaa356bbbf` |
| `02_design/storyboard.yaml` | `d8579c7f4cbf992b` |
| `01_script/script.yaml` | `1bc75f074e2148a0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 49.067s, tiếng 49.066s, lệch 0.001s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 49.067s, timing 49.100s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 49,1 giây qua tờ khung mỗi 2 giây (/tmp/anm/sheet.png), đối chiếu timing. Nhịp 2,3–4,6 giây mỗi khung. Ý khó (bẻ dòng S02, áp suất S03) chia thành 3 khung nối tiếp, cùng mặt cắt cánh, mỗi khung thêm một lớp. Không đoạn lê thê: khung dài nhất S05-02-a 4,6 giây có 3 lượt vào. Không chỗ dồn: các phần tử cách nhau ≥ 0,5 giây, trừ cặp mũi tên + nhãn 'lực nâng' cố ý vào cùng lúc. Timeline sẽ thêm nhịp thở và đuôi 1 giây → ~56 giây. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được từ hình và nhãn từ khoá: - máy bay + '400 tấn' trên đường băng → máy bay bay lên + 'Vì sao vậy?'; - mặt cắt cánh 'cánh cong, chếch lên' → dòng khí bị bẻ xuống, mũi tên xuống → mũi tên 'lực nâng' lên; - 'áp suất thấp/cao' → mũi tên ép lên, 'cùng một lực nâng'; - cột 'tốc độ x1/x2' với mũi tên 1/4 → máy bay chạy đà + '~300 km/h'; - máy bay nhìn trên 'cánh hơn 500 m²' + ô tạ '1 m² gánh 700 kg' → động cơ + mũi tên đẩy tới; - bốn lực 'Cánh + tốc độ = bay!' → màn kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | manifest.voice_source = estimate: chưa có giọng nháp (VieNeu-TTS chạy trên máy chủ dự án, bộ giọng gửi sau cổng này). Mục 'chỉ nghe' sẽ kiểm ở cổng voice, kèm animatic dựng lại theo giọng thật. Lời đã tự đủ nghĩa: mỗi câu nêu chủ thể ('cánh', 'không khí trên cánh', 'lực nâng', 'máy bay', 'động cơ'). |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung mỗi giây 0–5: - 0 s: ảnh bìa — câu hỏi ba dòng, máy bay ngóc mũi, Khỉ thắc mắc, tiếng whoosh. - 1 s: chuyển mờ sang đường băng, máy bay lăn vào từ trái. - 2–3 s: máy bay trên đường băng, số '400 tấn' bật lên (≈ 3,0 s). - 4 s: cắt sang máy bay ngóc mũi bay lên, 'Vì sao vậy?'. - 5 s: Khỉ thắc mắc bật. 4 thay đổi lớn trong 5 giây. Câu móc là nghịch lý 'nặng tới bốn trăm tấn… vậy mà nó vẫn bay lên được'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: thứ tự ý (bẻ dòng → áp suất → tốc độ, diện tích → động cơ → tóm lại), bố cục và điểm rơi ổn trên animatic. Chi tiết còn lại thuộc Tool 06: vẽ dòng khí khớp hình cánh khi chồng ô, mũi tên 4X dài đúng gấp 4. Sau lần này đã chỉnh ô mũi tên lực nâng, mũi tên khí xuống và hàng mũi tên ép cho chạm đúng mặt cánh (cổng design duyệt lại 12:25); dựng lại animatic 49,1 s, nhịp không đổi. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (4,41 âm tiết/giây, hiệu chỉnh trên giọng thật Xuân Vĩnh của 2 video trước), chưa có giọng nháp. Rủi ro: tốc độ thật lệch ±10% làm lệch điểm vào của hình. Xử lý: khi có giọng thật (bộ giọng qua máy chủ dự án), chạy voice to-animatic, dựng lại animatic và duyệt lại cổng này theo vp-giong-doc. |
