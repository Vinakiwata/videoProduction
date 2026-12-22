# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-22T16:15:51+07:00 · **Chốt:** 2026-12-22T16:15:53+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:f38c66c3be1c` |
| `01_script/script.yaml` | `306e8bf0eac05f48` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.1 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 13 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 61.5s, tốc độ trung vị 4.55 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 13 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.55. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Đếm đỉnh âm tiết từng đoạn (syl.py) so với số âm tiết kịch bản: 10/13 đoạn trong 0,88–1,17 (S05-01 lượt mới 21/19 = 1,11, phần dôi do tên Martin Luther). Ba đoạn cao hơn (S04-01 1,39; S04-02 1,37; S06-01 1,40) đều chứa năm 1539, 1554, 1848 đọc đủ thành chữ (mỗi năm khoảng 9 âm tiết), nên tỉ lệ cao là do cách đọc số chứ không phải thiếu chữ. Chưa nghe từng chữ bằng tai. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Kiểm bằng máy, chưa nghe bằng tai: doan_giong.json cho thấy cách đọc đã áp vào chữ gửi TTS: 'xtrat bua' (Strasbourg), 'phrai bua' (Freiburg), 'lu tho' (Luther), 'vich to ri a' (Victoria), 'win do' (Windsor), 'li vo ni a' (Livonia). Năm 1539, 1554, 1848 được đọc thành chữ: ba đoạn S04-01, S04-02, S06-01 có tỉ lệ âm tiết 1,37–1,40, đúng phần dôi khoảng 7–8 âm tiết của một năm đọc đủ. Chữ chưa có cách đọc riêng, chủ dự án nghe lại ở bản cuối: 'London Illustrated News' (S06-02, tỉ lệ 1,17), Estonia, Latvia (S03-02), Canada (S06-01), Martin (S05-01). |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo bản giọng voice_full.wav: đỉnh -1,50 dBFS, không cắt; khoảng lặng giữa các đoạn ở mức số không (không có tiếng rè nền); LRA 1,9 LU; độ dài 63,1 giây khớp manifest. Đoạn S05-01 đã đổi sang lượt 1 vì lượt 2 có 0,5 giây nhiễu -41 dB trước lời (làm phụ đề hiện sớm 0,44 giây); bản mới vào lời sau khoảng 0,1 giây, nhiễu đầu -50 dB. Không có bằng chứng méo hay bị cắt đầu/cuối câu. Mép đầu và cuối 13 đoạn thấp hơn mức đoạn 29–54 dB; riêng đầu S02-02 chỉ thấp hơn 20,7 dB nhưng là đoạn tăng dần 40 ms từ -90 dB (làm mờ vào, không cắt cứng), tiếng bật chữ 'T' vẫn còn. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Âm lượng đồng đều: tích hợp -16,1 LUFS. Cao độ trung vị 127 Hz, độ lệch giữa các đoạn 0,83 nửa cung (manifest pitch_spread_semitones). Tốc độ trung vị 4,55 âm tiết mỗi giây, cùng một giọng Xuân Vĩnh cho cả bài. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Đo cao độ S01-01: câu hỏi 'Vì sao cây thông lại là cây của Giáng Sinh?' kết thúc ở 1,66 s; 0,35 s cuối có f0 trung vị 132 Hz so với 123 Hz trước đó (lên khoảng 1,2 nửa cung), tức là có lên giọng ở cuối câu hỏi. Câu khẳng định sau đó trở về 117–128 Hz. Nhấn từ khoá chưa nghe bằng tai; chủ dự án nghe lại ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Giọng là preset VieNeu Xuân Vĩnh do chủ dự án đọc trên máy Mac, không phải giọng nhân bản. |
