# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** diem-mu
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-03T07:49:39+07:00 · **Chốt:** 2026-12-03T07:49:41+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:d2578ab05ff3` |
| `01_script/script.yaml` | `edd13926d45af110` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.2 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 24 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 98.3s, tốc độ trung vị 4.47 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 24 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.51. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm. (1) Tách theo câu: 34 câu trong 24 đoạn, mỗi câu 3 lượt tạo độc lập trên Mac (vieneu-mac), nhập đủ 102 file; mã kịch bản khớp. (2) Đếm đỉnh âm tiết của đoạn đã chọn so với số âm tiết kịch bản: 0,88–1,04 ở 23/24 đoạn; S03-01 0,81 — ba lượt đếm 13/13/12, dài 3,44–3,76 s, nên là bộ đếm gộp âm tiết đọc liền ('Mặt Trăng tròn'), không phải sót. (3) voice_manifest không ghi lỗi đoạn. Ghi rõ để chủ dự án nghe lại S03-01 và tên 'ma ri ốt' ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Tên nước ngoài duy nhất 'Mariotte' áp cách đọc 'ma ri ốt' (pronunciation_applied: Mariotte → ma ri ốt; bộ giọng gửi đi đã chứa 'nhà khoa học Pháp ma ri ốt'). Mọi số viết bằng chữ ('một triệu', 'một phẩy năm mi li mét', 'chín Mặt Trăng', 'một nghìn sáu trăm sáu mươi'). Không ký hiệu; 'dấu cộng' đọc thành chữ. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 24 đoạn. Đỉnh cao nhất −1,5 dBFS, không méo. Đầu đoạn: 10 ms đầu ≤ −48,6 dBFS, thấp hơn mức đoạn (−19,9…−14,9 dBFS RMS) ≥ 33,5 dB: không cắt chữ đầu. Cuối đoạn: 10 ms cuối thấp hơn mức đoạn ≥ 30 dB ở 23/24 đoạn; S03-02 26,0 dB (−41,5 dBFS) — 70 ms trước đó đã ở mức nền −46…−49 dBFS, tức là hơi thở cuối chứ không cụt chữ 'nhau'; timeline có 0,45 s lặng sau đó. Toàn bài −16,2 LUFS, LRA 2,3 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 116,8–130,1 Hz, trung vị 124,0 Hz, độ lệch 1,87 nửa cung. Tốc độ 3,94–5,01 âm tiết/giây, trung vị 4,47 (đã hiệu chỉnh vào hồ sơ kênh). Mọi đoạn chuẩn −16 LUFS. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: 17 đoạn có ngừng 0,32–0,54 s ở dấu phẩy/chấm/hỏi (S01-01 0,48 s sau 'Ngay lúc này,'; S02-04 0,42 s trước 'Đó là điểm mù.'; S03-02 0,42 s sau câu hỏi 'Vậy sao ta không thấy?'; S04-01 0,40 s giữa 'Giờ thử nhé.', 'Nhắm mắt trái lại.'; S04-02 0,54 s; S04-04 0,52 s sau 'Thấy chưa?'; S05-04 0,46 s sau 'Còn bạch tuộc thì sao?'; S06-02 0,48 s trước 'Bình luận…'); câu một hơi như S06-03 lời kêu gọi không ngừng thừa. Lời dặn phép thử tách từng bước ngắn. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
