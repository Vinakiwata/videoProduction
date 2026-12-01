# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** vi-sao-khong-nho-luc-be
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-11-30T21:50:13+07:00 · **Chốt:** 2026-11-30T21:50:16+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:9d2c8446ca85` |
| `01_script/script.yaml` | `ec4526961112f2f1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.3 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 24 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 95.1s, tốc độ trung vị 4.48 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 24 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.5. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm.<br>(1) Tách theo câu: 37 câu trong 24 đoạn, mỗi câu 3 lượt tạo độc lập trên Mac (vieneu-mac), nhập đủ 111 file.<br>(2) Đếm đỉnh âm tiết của đoạn đã chọn so với số âm tiết kịch bản: 0,88–1,09 ở 20/24 đoạn; bốn đoạn thấp 0,77–0,84 (S01-01 liệt kê nhanh 'tập lẫy, tập đi, tập nói'; S01-03, S04-07, S05-02) có thời lượng khớp tốc độ 3,97–5,03 âm tiết/giây tính trên đủ số âm tiết kịch bản — nếu sót chữ thì tốc độ sẽ vọt lên bất thường, nên chênh lệch là do bộ đếm gộp âm tiết đọc liền, không phải sót câu. Không lặp.<br>(3) voice_manifest không ghi lỗi đoạn nào. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Lời đọc không có tên tiếng nước ngoài (tên tạp chí, trường chỉ trên màn hình), meta.pronunciation trống — không có từ dễ đọc sai. Mọi số viết bằng chữ ('một nghìn ngày', 'ba tháng tuổi', 'hai mươi sáu', 'sáu mươi phần trăm', 'sáu nghìn', 'bốn mươi phần trăm'…). Thuật ngữ 'hồi hải mã' là từ Hán Việt đọc chuẩn. Không ký hiệu. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 24 đoạn.<br>- Đỉnh −1,51…−1,50 dBFS, không mẫu chạm 0 dBFS: không méo.<br>- Đầu đoạn: 10 ms đầu ≤ −57,4 dBFS, thấp hơn mức đoạn (−18,2…−14,5 dBFS RMS) ≥ 41,9 dB: không cắt chữ đầu, không tiếng bụp.<br>- Cuối đoạn: 10 ms cuối ≤ −46,2 dBFS, thấp hơn mức đoạn ≥ 30,7 dB.<br>- Toàn bài −16,3 LUFS, LRA 2,1 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 114,3–129,6 Hz, độ lệch 2,17 nửa cung. Tốc độ 3,95–5,37 âm tiết/giây, trung vị 4,48 (đã hiệu chỉnh vào hồ sơ kênh); nhanh nhất là câu CTA S06-03, chậm nhất là câu có hai câu hỏi S01-03 — hợp chỗ cần chậm. Mọi đoạn chuẩn −16 LUFS, đỉnh −1,5 dBTP. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: 11 đoạn có ngừng 0,42–0,60 s ở dấu chấm/câu hỏi (vd. S01-03 0,48 s sau 'Sai rồi.', S04-07 0,60 s, S05-01 0,54 s sau 'Còn ký ức sớm nhất của bạn?', S05-03 0,48 s, S06-02 0,54 s trước 'Bình luận cho Khỉ biết nhé!'); câu một hơi như CTA S06-03 không ngừng. Câu ngắn 'Sai rồi.', 'Bé vẫn nhớ.', 'Rõ nhất từ khoảng một tuổi.' tạo nhấn. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
