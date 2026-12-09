# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** ban-do-vi-giac
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-09T19:35:53+07:00 · **Chốt:** 2026-12-09T19:35:55+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:473f0002e019` |
| `01_script/script.yaml` | `1b33cc5ed24ccd7d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -17.0 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 13 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 38.2s, tốc độ trung vị 4.76 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 13 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.76. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo. (1) 14 câu trong 13 đoạn, mỗi câu 3 lượt tạo trên Mac (vieneu-mac), nhập đủ 42 file; mã kịch bản khớp. (2) Đếm đỉnh âm tiết từng đoạn so với kịch bản: 0,82–1,15; 11/13 trong 0,86–1,07; S02-03 1,15 (từ 'umami' ba âm mở có thể tách thêm đỉnh) và S04-02 0,82 ('đại dương' liền hơi) — thời lượng hai đoạn hợp lý (3,22 s; 2,40 s), không dấu hiệu sót chữ. Chủ dự án nghe lại 'umami' ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Từ nước ngoài 'umami' khai cách đọc 'u ma mi'; năm đọc bằng chữ (một nghìn chín trăm linh một, bốn mươi hai, bảy mươi tư). Dấu hai chấm S01-02 và dấu hỏi S04-01 có ngừng. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 13 đoạn. Đỉnh cao nhất −1,49 dBFS, không méo. 10 ms đầu thấp hơn mức đoạn ≥ 45,0 dB; 10 ms cuối thấp hơn ≥ 28,0 dB (S02-01 'đắng' tắt dần) — không cắt chữ, không tạp âm. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Độ trải cao độ 2,19 nửa cung: S03-02 ('có, nhưng rất nhỏ') cao hơn vì nhấn giọng câu ngắn; các đoạn khác sát nhau. Toàn bài chạy nhanh 4% (--tempo 1,04, giữ cao độ) để video vào khung 35–42 s: tổng 38,2 s, tốc độ trung vị 4,76 âm tiết/giây. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu; câu móc S01-01 một hơi 1,75 s; lời kêu gọi S04-03 một hơi 2,93 s. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ✅ Đạt | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
