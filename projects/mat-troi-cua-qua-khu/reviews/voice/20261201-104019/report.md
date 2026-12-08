# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** mat-troi-cua-qua-khu
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-01T10:40:19+07:00 · **Chốt:** 2026-12-01T10:40:21+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:ae6a3a46a93f` |
| `01_script/script.yaml` | `6206ea6100c9d2f6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.6 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 30 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 101.8s, tốc độ trung vị 4.61 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 30 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.61. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm. (1) Tách theo câu: 33 câu trong 30 đoạn, mỗi câu 3 lượt tạo độc lập trên Mac (vieneu-mac), nhập đủ 99 file; bộ giọng tạo từ kịch bản đã sửa câu S02-02 (mã kịch bản khớp). (2) Đếm đỉnh âm tiết của đoạn đã chọn so với số âm tiết kịch bản: 0,86–1,07 ở 28/30 đoạn; S02-01 0,79 và S05-04 0,76 — cả ba lượt của mỗi câu dài gần bằng nhau (2,40–2,48 s; 3,84–4,00 s) và tốc độ tính trên đủ số âm tiết là 5,6 và 4,55 âm tiết/giây, nếu sót chữ thì một lượt sẽ ngắn hẳn; nên chênh lệch do bộ đếm gộp âm tiết đọc liền ('năm mươi', 'ki lô mét'), không phải sót. Không lặp. (3) voice_manifest không ghi lỗi đoạn. Ghi rõ để chủ dự án nghe lại S02-01 và S05-04 ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Tên nước ngoài duy nhất 'neutrino' khai meta.pronunciation 'nơ tri nô' và đã áp vào câu đọc (pronunciation_applied trong manifest; câu S04-02, S04-03 trong bộ giọng ghi 'nơ tri nô'). Tên thí nghiệm, tạp chí chỉ trên màn hình. Mọi số viết bằng chữ ('một trăm năm mươi triệu', 'ba trăm nghìn', 'bảy vòng rưỡi', 'tám phút hai mươi giây', 'mười lăm triệu độ', 'một trăm bảy mươi nghìn năm', 'một trăm tỉ', 'năm hai nghìn không trăm mười bảy/mười bốn'). 'ki lô mét', 'mi li mét' viết rời theo cách đọc. Không ký hiệu. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 30 đoạn. Đỉnh cao nhất −1,46 dBFS, không mẫu chạm 0 dBFS: không méo. Đầu đoạn: 10 ms đầu ≤ −56,3 dBFS, thấp hơn mức đoạn (−19,5…−15,0 dBFS RMS) ≥ 38,2 dB: không cắt chữ đầu, không tiếng bụp. Cuối đoạn: 10 ms cuối ≤ −47,6 dBFS, thấp hơn mức đoạn ≥ 30,9 dB. Toàn bài −16,6 LUFS, LRA 3.0 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 119,4–128,0 Hz, trung vị 123,1 Hz, độ lệch 1,2 nửa cung — đồng đều hơn video trước. Tốc độ 3,76–5,29 âm tiết/giây, trung vị 4,61 (đã hiệu chỉnh vào hồ sơ kênh); nhanh nhất là câu mở và câu CTA, chậm hơn ở câu có số liệu. Mọi đoạn chuẩn −16 LUFS. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: 8 đoạn có ngừng 0,40–0,58 s ở dấu phẩy/chấm/hai chấm (S03-02 0,58 s sau 'lõi Mặt Trời,'; S03-05 0,44 s giữa 'Đi thẳng… hơn hai giây.' và 'Đi lòng vòng…'; S04-02 0,40 s sau 'Có.'; S04-03 0,56 s; S05-02 0,44 s; S05-03 0,50 s; S05-04 0,40 s sau 'Nhưng nhớ nhé:'; S06-02 0,54 s trước 'Bình luận cho Khỉ biết nhé!'); câu một hơi như CTA S06-03 không ngừng. Câu ngắn 'Có.', 'Nhưng tám phút mới chỉ là chặng cuối.' tạo nhấn. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
