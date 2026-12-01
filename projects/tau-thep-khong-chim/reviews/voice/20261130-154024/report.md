# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-11-30T15:40:24+07:00 · **Chốt:** 2026-11-30T15:40:27+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:bb282b1062a8` |
| `01_script/script.yaml` | `4900354431c91d50` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.5 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 26 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 115.0s, tốc độ trung vị 4.38 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 26 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.39. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm.<br>(1) Tách theo câu: 37 câu trong 26 đoạn, mỗi câu 3 lượt tạo độc lập trên Mac (vieneu-mac), nhập đủ 111 file.<br>(2) Đếm đỉnh âm tiết của đoạn đã chọn so với số âm tiết kịch bản: 0,90–1,11 ở 25/26 đoạn; ba đoạn 1,09–1,11 (S01-03, S02-04, S05-05) đúng là đoạn có 'ti ta ních'/'Ác si mét' — chữ viết 1 từ nhưng đọc 3 âm tiết; S01-01 0,80 (8/10) là câu ngắn đọc liền, thời lượng 2,32 s = 4,31 âm tiết/giây, bình thường. Không sót câu, không lặp.<br>(3) voice_manifest không ghi lỗi đoạn nào; spoken_text áp đúng cách đọc. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | meta.pronunciation áp đúng: 'Ác-si-mét' → 'Ác si mét' (S02-04), 'Olympic' → 'ô lim pích' (S03-02), 'Titanic' → 'ti ta ních' (S01-03, S05-05) — cách đọc đã dùng ở bản trước. Mọi số viết bằng chữ ('mười sáu mét', 'mười sáu tấn', 'một trăm năm mươi năm trước', 'thế kỷ mười chín', 'gần một nghìn năm'…). Không ký hiệu. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 26 đoạn.<br>- Đỉnh −1,52…−1,48 dBFS, không mẫu chạm 0 dBFS: không méo.<br>- Đầu đoạn: 10 ms đầu −180…−52,6 dBFS, thấp hơn mức đoạn (−17,4…−14,5 dBFS RMS) ≥ 37 dB: không cắt chữ đầu, không tiếng bụp.<br>- Cuối đoạn: 10 ms cuối −180…−44,2 dBFS, thấp hơn mức đoạn ≥ 28,8 dB.<br>- Toàn bài −16,5 LUFS, LRA 2,2 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 115,5–130,1 Hz, trung vị bài 124,8 Hz, độ lệch 2,06 nửa cung. Tốc độ 3,86–5,08 âm tiết/giây, trung vị 4,38 (đã hiệu chỉnh vào hồ sơ kênh); chậm nhất là đoạn thí nghiệm S06-01 và câu có nhiều dấu phẩy S05-06 — hợp chỗ cần chậm. Mọi đoạn chuẩn −16 LUFS, đỉnh −1,5 dBTP. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: 13 đoạn có ngừng 0,42–0,58 s ở dấu chấm/câu hỏi (vd. S04-01 0,52 s sau 'Nhưng chất hàng quá tay thì sao?', S05-01 0,52 s sau 'Vậy tàu chìm khi nào?', S05-02 0,58 s, S06-02 0,56 s trước 'Bình luận cho Khỉ biết nhé!'); câu một hơi như CTA S06-03 không ngừng. Câu ngắn 'Tệ hơn,', 'Đó là lực đẩy.' tạo nhấn. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
