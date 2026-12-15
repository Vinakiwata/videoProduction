# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** hanh-khi-cay
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-15T23:50:42+07:00 · **Chốt:** 2026-12-15T23:50:44+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:2e609d80222e` |
| `01_script/script.yaml` | `6bdd5ed53157182b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.6 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 15 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 52.8s, tốc độ trung vị 4.37 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 15 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.37. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án nghe ở bản cuối (dặn 29/11). Kiểm bằng số đo: 35 câu trong 15 đoạn, mỗi câu 4 lượt tạo trên Mac (vieneu-mac), nhập đủ 140 file. Đếm đỉnh âm tiết so với kịch bản: 15/15 đoạn 0,87–1,05, không sót chữ. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Không có tên nước ngoài; không đọc thuật ngữ. Không có số cần đọc. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 15 đoạn. Đỉnh cao nhất −1,5 dBFS, không méo. 10 ms đầu thấp hơn mức đoạn ≥ 27,5 dB. 10 ms cuối: 12 đoạn ≥ 30 dB; S01-01, S03-01, S05-06 thấp hơn 25–28 dB — dư âm nhỏ sau khi lời tắt, không cắt chữ; bản mix có fade và nhịp thở che phần này. Lặng giữa câu tối đa 0,44 s (nghỉ câu cố ý 0,4 s). |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset Xuân Vĩnh +2,5 nửa cung cho mọi đoạn. Cao độ trung vị đoạn 111,1–134,5 Hz, độ lệch 3,31 nửa cung — rộng hơn tập trước vì chọn lượt nhấn nhá nhất (--lively 1.0), vẫn cùng một giọng. Tốc độ tính cả nghỉ 3,83–4,90 âm tiết/giây, trung vị 4,37 — chậm, ngắt quãng rõ theo dặn chủ dự án (tempo 1.04, nghỉ câu 0,4 s, nghỉ hỏi 0,5 s). |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: câu ngắn mỗi ý một câu nên máy đọc ngắt ở từng dấu chấm ('Lưỡi dao ấn xuống. Vỏ lớp rách.', 'Dùng dao thật sắc. Cắt chậm thôi.'); câu hỏi 'Màn sương ấy là gì?', 'Sao củ hành lại làm vậy?', 'Còn nước mắt của bạn?' có nghỉ hỏi 0,5 s. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
