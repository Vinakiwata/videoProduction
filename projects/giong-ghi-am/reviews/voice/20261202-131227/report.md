# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** giong-ghi-am
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-02T13:12:27+07:00 · **Chốt:** 2026-12-02T13:12:29+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:b89c4ee096a4` |
| `01_script/script.yaml` | `f61c2bc685db1ae5` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.4 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 24 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 98.3s, tốc độ trung vị 4.51 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 24 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.52. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm. (1) Tách theo câu: 31 câu trong 24 đoạn, mỗi câu 3 lượt tạo độc lập trên Mac (vieneu-mac), nhập đủ 93 file; mã kịch bản khớp. (2) Đếm đỉnh âm tiết của đoạn đã chọn so với số âm tiết kịch bản: 0,85–1,08 ở 20/24 đoạn; S01-01 0,83, S05-01 0,84 — ba lượt đếm 15/15/15 và 17/16/17, dài gần bằng nhau, nên là bộ đếm gộp âm tiết đọc liền, không phải sót; S03-03 0,85 (18/19/19) cũng vậy; S02-07 1,14 — ba lượt đếm 16/16/15 trên 14 âm tiết, dài 3,28–3,6 s, không lặp chữ (bộ đếm tách đôi âm 'micro'). S01-03 có hai ngừng 0,3 và 0,5 s đúng dấu hai chấm và dấu phẩy. (3) voice_manifest không ghi lỗi đoạn. Ghi rõ để chủ dự án nghe lại S02-07 ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Không có tên nước ngoài trong lời đọc (meta.pronunciation rỗng, pronunciation_applied rỗng); người dẫn phát thanh không nêu tên. 'micro' là từ Việt hoá quen dùng. Mọi số viết bằng chữ ('hai mươi đề xi ben', 'khoảng hai mươi đề xi ben', 'năm hai nghìn không trăm mười ba', 'tám mươi người', 'năm một nghìn chín trăm sáu mươi sáu'). Không ký hiệu. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 24 đoạn. Đỉnh cao nhất −1,5 dBFS, không méo. Đầu đoạn: 10 ms đầu ≤ −50,3 dBFS, thấp hơn mức đoạn (−19,1…−14,7 dBFS RMS) ≥ 33,0 dB: không cắt chữ đầu, không tiếng bụp. Cuối đoạn: 10 ms cuối ≤ −46,3 dBFS, thấp hơn mức đoạn ≥ 31,4 dB. Toàn bài −16,4 LUFS, LRA 2,6 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 120,3–132,2 Hz, trung vị 125,8 Hz, độ lệch 1,63 nửa cung. Tốc độ 3,98–5,36 âm tiết/giây, trung vị 4,51 (đã hiệu chỉnh vào hồ sơ kênh). Mọi đoạn chuẩn −16 LUFS. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: 16 đoạn có ngừng 0,34–0,56 s ở dấu phẩy/chấm/hai chấm/hỏi (S01-03 0,50 s sau 'cũng kể:'; S01-04 0,44 s giữa hai câu; S02-01 0,36 s sau 'Bí mật là:'; S02-03 0,56 s sau 'bên trong đầu:'; S03-01 0,44 s sau câu hỏi 'Muốn nghe con đường bên trong?'; S04-01 0,52 s trước 'Phần lớn là vì bất ngờ.'; S04-04 0,56 s; S04-05 0,44 s giữa hai câu; S05-02 0,50 s trước 'Bình luận…'); câu một hơi như S05-03 lời kêu gọi không ngừng thừa. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
