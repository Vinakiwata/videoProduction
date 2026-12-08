# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** mau-sac-bien-mat
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-03T15:05:15+07:00 · **Chốt:** 2026-12-03T15:05:17+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:6d1ebabdbd67` |
| `01_script/script.yaml` | `176cde4f4152f0c0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.4 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 24 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 78.1s, tốc độ trung vị 4.51 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 24 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.53. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm. (1) Tách theo câu: 28 câu trong 24 đoạn, mỗi câu 3 lượt tạo độc lập trên Mac (vieneu-mac), nhập đủ 84 file; mã kịch bản khớp. (2) Đếm đỉnh âm tiết của đoạn đã chọn so với số âm tiết kịch bản: 0,86–1,07 ở 22/24 đoạn; hai lời đếm ngắn S02-04 'Còn mười lăm giây' (3/4) và S02-08 'Còn năm giây' (2/3) dài 0,9 s và 0,7 s, đúng 4,4 và 4,3 âm tiết/giây, ba lượt mỗi câu dài 1,04/1,04/1,04 s và 0,96/0,80/0,88 s — bộ đếm gộp âm tiết đọc liền, không phải sót. (3) voice_manifest không ghi lỗi đoạn. Ghi rõ để chủ dự án nghe lại tên 'trốc xơ lơ' và hai lời đếm ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Tên nước ngoài duy nhất 'Troxler' áp cách đọc 'trốc xơ lơ' (pronunciation_applied: Troxler → trốc xơ lơ; bộ giọng gửi đi đã chứa 'mang tên trốc xơ lơ'). Mọi số viết bằng chữ ('hai mươi giây', 'mười lăm giây', 'mười giây', 'năm giây', 'một nghìn tám trăm linh bốn'). Không ký hiệu trong lời đọc. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 24 đoạn. Đỉnh cao nhất −1,5 dBFS, không méo. Đầu đoạn: 10 ms đầu thấp hơn mức đoạn (−19,9…−14,7 dBFS RMS) ≥ 36,8 dB: không cắt chữ đầu. Cuối đoạn: 10 ms cuối thấp hơn mức đoạn ≥ 30 dB ở 23/24 đoạn; S04-07 29,4 dB — đuôi chữ 'gì' hạ dần, không cụt; timeline có nhịp thở sau đó. Toàn bài −16,4 LUFS; LRA 6,8 LU do các khoảng lặng có chủ đích của phép thử (4,4 + 4,1 + 3,2 + 4,3 s). |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 112,3–140,4 Hz, trung vị 124,5 Hz; 22/24 đoạn trong 115–129 Hz. Ngoại lệ S02-10 'Giờ chớp mắt, hoặc liếc đi chỗ khác' 140,4 Hz: cả ba lượt đều cao hơn các câu khác khoảng 3 nửa cung (đo f0 từng lượt), dây chuyền đã chọn lượt thấp nhất; đây là lời báo kết thúc phép thử, giọng hào hứng hợp ngữ cảnh. Tốc độ 3,55–5,05 âm tiết/giây, trung vị 4,51 (đã hiệu chỉnh vào hồ sơ kênh). Mọi đoạn chuẩn −16 LUFS. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: ngừng 0,28–0,6 s ở dấu phẩy/chấm/hỏi trong các đoạn dài (S01-01 0,6 s; S03-03 0,52 s ở dấu hai chấm; S04-01 0,54 s; S04-03 0,56 s; S05-03 0,52 s sau câu hỏi 'Bạn thấy màu mất sau bao nhiêu giây?'); lời đếm phép thử là câu đơn ngắn, khoảng lặng giữa các lời đếm do kịch bản đặt (silent 3,2–4,4 s, chỉnh để lời đếm khớp đồng hồ); lời kêu gọi S05-04 một hơi. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
