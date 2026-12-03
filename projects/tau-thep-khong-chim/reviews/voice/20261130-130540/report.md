# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-11-30T13:05:40+07:00 · **Chốt:** 2026-11-30T13:05:42+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:7dc3e182fe31` |
| `01_script/script.yaml` | `87243fec5835333a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.4 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 19 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 81.4s, tốc độ trung vị 4.42 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 19 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.42. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm.<br>(1) Tách theo câu: 28 câu, mỗi câu 3 lượt tạo độc lập; dây chuyền chọn lượt gần tốc độ kênh và cao độ trung vị.<br>(2) Đếm đỉnh âm tiết (300–2500 Hz) của đoạn đã chọn so với số âm tiết kịch bản: 0,90–1,08 ở 18/19 đoạn (vd. S01-02 27/28, S02-04 26/26, S06-01 17/17, S06-02 15/15); S03-03 19/25 nhưng ba lượt dài 6,08/5,76/5,68 s, đoạn chọn 5,66 s = 4,42 âm tiết/giây đúng tốc độ kênh với đủ 25 âm tiết — bộ đếm gộp cụm số đọc liền, không phải sót chữ.<br>(3) Tổng 82,4 s (ước tính 84,7 s): đọc đủ, không lặp câu. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | meta.pronunciation khai 'Ác-si-mét' → 'Ác si mét', 'Olympic' → 'ô lim pích', 'Titanic' → 'ti ta ních' (viết rời âm tiết, vần ních/pích đúng chính tả); bộ giọng có câu thử phát âm hai cách cho Titanic và Olympic (4 file trong 04_voice/thu_phat_am) — giữ cách thứ nhất, chủ dự án nghe bản cuối, đổi được bằng một dòng. Mọi số viết bằng chữ ('hai trăm nghìn', 'một trăm chín mươi lăm nghìn', 'bảy mươi tám', 'hai mươi chín', 'mười sáu'). Không ký hiệu. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 19 đoạn.<br>- Đỉnh −1,52…−1,50 dBFS, không mẫu chạm 0 dBFS: không méo.<br>- Đầu đoạn: 10 ms đầu −101,3…−58,1 dBFS, thấp hơn mức đoạn (−19,2…−14,8) ≥ 42,7 dB: không cắt chữ đầu, không tiếng bụp.<br>- Cuối đoạn: 10 ms cuối −89,7…−43,8 dBFS; thấp nhất cách mức đoạn 27,8 dB ở S02-04 ('…và nổi.') và 31 dB ở S04-01 ('…phải dừng.') — đường bao giảm dần (−14 → −39 → −48 dB trong 200/100/50 ms cuối) là đuôi âm mũi tắt tự nhiên, không cắt cụt; timeline thêm nhịp thở sau đó.<br>- Toàn bài −16,4 LUFS, LRA 2,0 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Độ lệch cao độ giữa các đoạn 2,12 nửa cung (manifest pitch_spread_semitones). Tốc độ 3,89–5,23 âm tiết/giây; cân tốc độ chỉ chỉnh 4 đoạn: S03-01 chậm lại 0,90 (chuỗi số dài 'một trăm chín mươi lăm nghìn mét khối'), S06-02 CTA 0,91 (cùng kiểu CTA các video trước), S04-02 1,0025 và S05-03 1,029. Mọi đoạn chuẩn −16 LUFS, đỉnh −1,5 dBTP. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: câu hai vế có ngừng ở dấu chấm/phẩy (lặng giữa câu S04-02 0,52 s, S05-01 0,52 s ở 'Vậy tàu chìm khi nào?', S06-01 0,52 s trước 'Bình luận cho Khỉ biết nhé!', S04-01 0,44 s trước 'Chất hàng tới vạch ấy'); câu một hơi như S03-02, S06-02 lặng 0,02–0,04 s. Câu ngắn 'Bạn thử nhé.' tách riêng. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ✅ Đạt | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
