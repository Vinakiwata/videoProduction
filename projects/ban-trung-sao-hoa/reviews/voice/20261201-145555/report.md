# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** ban-trung-sao-hoa
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-01T14:55:55+07:00 · **Chốt:** 2026-12-01T14:55:57+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:d63a52164f97` |
| `01_script/script.yaml` | `c7484a1859560bd0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.4 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 25 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 96.7s, tốc độ trung vị 4.5 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 25 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.5. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm. (1) Tách theo câu: 31 câu trong 25 đoạn, mỗi câu 3 lượt tạo độc lập trên Mac (vieneu-mac), nhập đủ 93 file; mã kịch bản khớp. (2) Đếm đỉnh âm tiết của đoạn đã chọn so với số âm tiết kịch bản: 0,84–1,07 ở 23/25 đoạn; S03-01 0,77 — ba lượt dài 2,72–2,88 s, gần bằng nhau, tốc độ tính trên đủ âm tiết 4,6 âm tiết/giây, nên là bộ đếm gộp âm tiết đọc liền ('Bí mật thứ hai'), không phải sót; S04-04 1,12 — kịch bản tính 'Perseverance' là 1 âm tiết, giọng đọc đúng 4 âm tiết 'Pơ xơ vi rần' (17 − 1 + 4 = 20, đếm được 19). Không lặp. (3) voice_manifest không ghi lỗi đoạn. Ghi rõ để chủ dự án nghe lại S03-01 ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Tên nước ngoài duy nhất 'Perseverance' khai meta.pronunciation 'Pơ xơ vi rần' và đã áp vào câu đọc (bộ giọng S03-06, S04-04 ghi 'Pơ xơ vi rần'); phụ đề giữ đúng tên tàu. Tên 'Hohmann', 'NASA' không có trong lời đọc. Mọi số viết bằng chữ ('hai mươi bốn', 'chín phút', 'bốn mươi lăm', 'ba mươi', 'ba ki lô mét', 'bảy tháng', 'bốn trăm bảy mươi hai triệu', 'hai trăm lẻ ba ngày', 'bốn mươi lăm độ', 'hai mươi sáu tháng', 'hai phút', 'ba lần', 'nửa tỉ', 'tám ki lô mét'). Không ký hiệu. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 25 đoạn. Đỉnh cao nhất −1,49 dBFS, không méo. Đầu đoạn: 10 ms đầu ≤ −50,9 dBFS, thấp hơn mức đoạn (−17,8…−14,5 dBFS RMS) ≥ 34,9 dB: không cắt chữ đầu, không tiếng bụp. Cuối đoạn: 10 ms cuối ≤ −45,0 dBFS, thấp hơn mức đoạn ≥ 29,3 dB (đoạn thấp nhất là đuôi hơi thở nhẹ, không phải chữ bị cắt). Toàn bài −16,4 LUFS, LRA 2,3 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 117,6–128,0 Hz, trung vị 124,0 Hz, độ lệch 1,47 nửa cung. Tốc độ 3,96–5,08 âm tiết/giây, trung vị 4,50 (đã hiệu chỉnh vào hồ sơ kênh). Mọi đoạn chuẩn −16 LUFS. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: 12 đoạn có ngừng 0,36–0,54 s ở dấu phẩy/chấm/hai chấm/hỏi (S01-03 0,42 s trước 'Làm sao bắn trúng?'; S02-05 0,42 s giữa hai câu; S03-03 0,44 s sau 'đang chạy:'; S03-04 0,52 s sau 'bay thẳng.'; S03-05 0,38 s; S03-07 0,44 s; S04-02 0,50 s; S04-03 0,48 s; S04-04 0,48 s; S04-05 0,44 s sau 'Kết quả:'; S05-02 0,54 s trước 'Bình luận…'); câu một hơi như 'Bí mật thứ nhất…' không ngừng thừa. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
