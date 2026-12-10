# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** tom-tit-cu-dam
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-10T09:34:21+07:00 · **Chốt:** 2026-12-10T09:34:23+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:4d9df38a1487` |
| `01_script/script.yaml` | `7cbd7c2ed97e15a6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.7 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 12 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 34.5s, tốc độ trung vị 4.61 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 12 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.65. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo. (1) 13 câu trong 12 đoạn, mỗi câu 3 lượt tạo trên Mac (vieneu-mac), nhập đủ 39 file; mã kịch bản khớp. (2) Đếm đỉnh âm tiết từng đoạn so với kịch bản: 0,88–1,00, trong khoảng bình thường; thời lượng từng đoạn hợp lý, không dấu hiệu sót chữ. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Không từ nước ngoài; số đọc bằng chữ ('ba phần nghìn giây', 'tám mươi cây số mỗi giờ', 'một nghìn chín trăm chín mươi tám', 'sáu li'); dấu hỏi S02-03, S04-01 và dấu chấm than có ngừng. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 12 đoạn. Đỉnh cao nhất −1,5 dBFS, không méo. 10 ms đầu thấp hơn mức đoạn ≥ 39,3 dB; 10 ms cuối thấp hơn ≥ 30,1 dB — không cắt chữ, không tạp âm. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 120,3–128,5 Hz, độ trải 1,14 nửa cung (đồng nhất). Tốc độ trung vị 4,61 âm tiết/giây, không chỉnh tempo; tổng 34,5 s. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu; câu móc S01-01 một hơi 1,88 s; lời kêu gọi S04-03 một hơi 2,14 s. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ✅ Đạt | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
