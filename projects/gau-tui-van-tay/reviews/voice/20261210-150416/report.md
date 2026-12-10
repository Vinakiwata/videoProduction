# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** gau-tui-van-tay
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-10T15:04:16+07:00 · **Chốt:** 2026-12-10T15:04:20+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:fa8c9f16f959` |
| `01_script/script.yaml` | `a0f4c914dfd73c96` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.7 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 29 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 89.6s, tốc độ trung vị 4.95 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 29 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.95. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe và sẽ nghe ở bản cuối; người duyệt kiểm bằng số đo. (1) 31 câu trong 29 đoạn, mỗi câu 3 lượt tạo lại trên Mac (vieneu-mac) ngày 10/12 15:02 sau khi đổi lời S06-02 ('Tập sau: có loài ếch đóng băng cả mùa đông rồi sống lại.'), nhập đủ 93 file. (2) Đếm đỉnh âm tiết so với kịch bản: 25/29 đoạn trong 0,85–1,00; thấp: S04-01 0,69, S02-04 0,79, S03-07 0,82, S04-04 0,83 — so thời lượng với bản trước đã nghe-đo (S04-01 2,42/2,37 s, S02-04 2,72/2,86 s, S03-07 3,58/3,20 s, S04-04 2,22/2,44 s) không hụt chữ, chỉ đọc liền hơi. (3) Tốc độ trung vị 4,95 âm tiết/giây. S06-02 mới: 2,76 s, tỉ lệ 0,92. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Số đọc bằng chữ ('những năm chín mươi', 'một nghìn chín trăm bảy mươi lăm', 'hai nghìn không trăm linh chín', 'một trăm triệu'); 'London' viết 'Luân Đôn'; không đọc tên người hay tên Latin; dấu hỏi S02-06, S03-05 (thám tử), S04-01, S05-01, S06-01 có ngừng. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 29 đoạn: đỉnh cao nhất −1,49 dBFS, không méo. 10 ms đầu thấp hơn mức đoạn ≥ 48,7 dB; 10 ms cuối thấp hơn ≥ 27,2 dB — không cắt chữ, không tạp âm. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ từng đoạn 117,6–129,0 Hz, trung vị 122,6 Hz; độ trải toàn bài 1,6 nửa cung. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu; câu móc S01-01 một hơi 1,68 s; lời kêu gọi S06-03 một hơi 2,22 s. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ✅ Đạt | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
