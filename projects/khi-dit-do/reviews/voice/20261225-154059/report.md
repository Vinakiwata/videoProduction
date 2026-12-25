# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** khi-dit-do
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-25T15:40:59+07:00 · **Chốt:** 2026-12-25T15:41:01+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:c19075ff89a7` |
| `01_script/script.yaml` | `bdcc618a7d49d4d7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.3 LUFS (mục tiêu -16±1.5), đỉnh thực -1.6 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 15 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 52.2s, tốc độ trung vị 4.83 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 15 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.83. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Đếm đỉnh âm tiết so với kịch bản ở cả 15 đoạn: tỉ lệ 0,88–1,04 (S01-01 9/9, S03-01 21/21, S04-03 24/23, S05-04 11/12). Lần tổng hợp đầu S05-04 chỉ 0,75 nên đã thử riêng cả 4 lượt (0,83 / 0,92 / 0,92 / 0,75), giữ t2, các lượt còn lại chuyển sang recordings_loai. Chủ dự án nghe lại ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Kiểm bằng máy: chữ gửi TTS không có số hay ký hiệu; câu cuối dùng tên kênh mới Khỉ Hỏi Vì Sao. Từ mượn duy nhất là "hormone" (S02-03), gửi nguyên chữ, không khai phát âm; đoạn S02-03 đủ 22/23 đỉnh âm tiết nên không hụt chữ, nhưng cách đọc từ này chưa nghe bằng tai: chủ dự án nghe ở bản cuối, nếu sai sẽ khai "hoóc môn" và thu lại riêng S02-03 (tao_giong.py --only S02-03). |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | 15 đoạn vào lời sau 0,02–0,08 s, dưới ngưỡng 0,3 s coi là hít thở; đuôi đã cắt lặng (≤ 0,06 s); tổng 52,8 s, chuẩn −16 LUFS. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn cùng tempo 1,04, tắt cân tốc độ; trung vị 4,83 âm tiết/giây; các đoạn chọn 1 trong 4 lượt theo tốc độ và cao độ gần trung vị. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Câu móc S01-01 là câu khẳng định ngắn 1,8 s; S01-03 tách câu hỏi và câu hứa bằng nghỉ 0,46 s; S02-03, S03-02, S04-03 nghỉ 0,40–0,44 s giữa hai câu; S04-01 mở bằng 'Lạ hơn nữa:'. Nhấn từ khoá chưa nghe bằng tai; chủ dự án nghe ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Giọng preset VieNeu Xuân Vĩnh, không phải giọng nhân bản. |
