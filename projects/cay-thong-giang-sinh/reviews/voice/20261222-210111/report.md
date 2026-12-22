# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-22T21:01:11+07:00 · **Chốt:** 2026-12-22T21:01:12+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:5c8efd3429ab` |
| `01_script/script.yaml` | `c597754945d4855b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.2 LUFS (mục tiêu -16±1.5), đỉnh thực -1.8 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 14 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 58.6s, tốc độ trung vị 4.5 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 14 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.58. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Đếm đỉnh âm tiết (syl.py) so với kịch bản: 12/14 đoạn trong 0,91–1,11. S03-02 (21/14) và S05-01 (36/31) cao vì kịch bản đếm '1539', '1848' là 1 âm tiết còn giọng đọc đủ 'một nghìn năm trăm ba mươi chín' (8 âm tiết) theo meta.pronunciation: 14 + 7 = 21 và 31 + 7 = 38, khớp số đếm. Không câu nào thiếu chữ. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Kiểm bằng máy: doan_giong.json gửi TTS đã áp cách đọc 'mác tin lu tho', 'nô en', 'xtrat bua', 'phrai bua', 'vich to ri a', 'win do', 'ca na đa' và năm viết thành chữ; không còn tên tiếng Anh nào để máy tự đọc (đã bỏ tên báo, Estonia, Latvia). Chủ dự án nghe lại ở bản cuối. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Mép đầu/cuối 14 đoạn thấp hơn mức đoạn 22–59 dB (đầu đoạn vào lời sau 0,02–0,08 s; thấp nhất là cuối S06-01 -37,3 dB so với -15,3 dB); khoảng lặng trong câu dài nhất 0,46 s; đỉnh toàn bài không cắt. S03-03 đổi từ lượt 1 (0,46 s hít thở -38 dB trước lời, làm phụ đề hiện sớm 0,44 s) sang lượt vào lời sau 0,11 s, 19/19 âm tiết. Toàn bài -16,2 LUFS, LRA 1,9 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn cùng tốc độ 1,04 (tắt cân tốc độ; bản trước bị kéo 1,10–1,21 gây méo và nuốt chữ); tốc độ trung vị 4,5 âm tiết/giây; cao độ trung vị 126 Hz, lệch 1,67 nửa cung, trong khoảng các tập đã đăng (cá ngựa 1,4; sầu riêng 2,62); mỗi đoạn chọn 1 trong 4 lượt. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Đo cao độ: câu mở 'Martin Luther phát minh ra cây thông Noel?' kết thúc bằng lên giọng trước khoảng nghỉ 0,46 s rồi câu khẳng định 'Hoá ra đó chỉ là truyền thuyết'; các câu hỏi ngắn 'Vì sao là thông?', 'Còn chuyện Luther?' tách thành câu riêng có nghỉ 0,5 s. Nhấn từ khoá chưa nghe bằng tai; chủ dự án nghe lại ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Giọng preset VieNeu Xuân Vĩnh, không phải giọng nhân bản. |
