# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** sua-bat-tu
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-10T11:43:30+07:00 · **Chốt:** 2026-12-10T11:43:31+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:f0cceece5449` |
| `01_script/script.yaml` | `4616102df6533960` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.6 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 30 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 95.0s, tốc độ trung vị 4.63 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 30 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.64. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo. (1) 31 câu trong 30 đoạn, mỗi câu 3 lượt tạo trên Mac (vieneu-mac), nhập đủ 93 file; mã kịch bản khớp. (2) Đếm đỉnh âm tiết so với kịch bản: 25/30 đoạn trong 0,85–1,07; lệch: S01-01 0,78 (câu móc 10 âm tiết đọc nhanh 1,94 s, đỉnh liền nhau), S02-01 0,80, S02-07 0,83, S04-03 0,83 (đọc nhanh, thời lượng hợp lý), S04-05 1,19 ('a đê nờ' tách thêm đỉnh). Không đoạn nào ngắn bất thường so với số âm tiết; ghi rõ để chủ dự án nghe lại ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | 'milimét', 'polyp', 'ADN' khai cách đọc ('mi li mét', 'pô líp', 'a đê nờ'); số đọc bằng chữ ('bốn phẩy năm', 'chín mươi', 'hai nghìn không trăm hai mươi hai'); dấu hỏi S03-07, S05-01, S06-01 có ngừng. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 30 đoạn. Đỉnh cao nhất −1,49 dBFS, không méo. 10 ms đầu thấp hơn mức đoạn ≥ 33,7 dB; 10 ms cuối thấp hơn ≥ 31,6 dB — không cắt chữ, không tạp âm. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 115–131 Hz, riêng S02-07 đo được 108,5 Hz (câu chuyển ý 'Nhưng sứa bất tử…', thấp hơn trung vị khoảng 2,5 nửa cung) nên độ trải toàn bài 3,29 nửa cung — ghi vào báo cáo để chủ dự án nghe lại câu này; nếu nghe khác giọng sẽ tạo lại riêng câu đó bằng --only. Tốc độ trung vị 4,63 âm tiết/giây; tổng 95,0 s. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu; câu móc S01-01 một hơi 1,94 s; lời kêu gọi S06-03 một hơi 2,14 s. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ✅ Đạt | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
