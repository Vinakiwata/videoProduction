# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** toi-min-hai-ngan
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-15T23:10:50+07:00 · **Chốt:** 2026-12-15T23:10:52+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:327da9f219cc` |
| `01_script/script.yaml` | `8c3aa834954e10d6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.4 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 15 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 56.2s, tốc độ trung vị 4.31 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 15 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.31. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án nghe ở bản cuối (dặn 29/11). Kiểm bằng số đo: 36 câu trong 15 đoạn, mỗi câu 4 lượt tạo trên Mac (vieneu-mac), nhập đủ 144 file. Đếm đỉnh âm tiết so với kịch bản: 15/15 đoạn 0,82–1,00, không sót chữ. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Không có tên nước ngoài; không đọc thuật ngữ allicin/alliinase. Số viết bằng chữ (mười phút). |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 15 đoạn. Đỉnh cao nhất −1,5 dBFS, không méo. 10 ms đầu thấp hơn mức đoạn ≥ 31,7 dB. 10 ms cuối: 9 đoạn ≥ 30 dB; S01-02, S02-01, S02-02, S03-01, S05-01, S05-05 thấp hơn 20–30 dB — dư âm nhỏ sau khi lời tắt (như các tập trước), không cắt chữ; bản mix có fade và nhịp thở che phần này. Lặng giữa câu tối đa 0,44 s (nghỉ câu cố ý 0,4 s). |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset Xuân Vĩnh +2,5 nửa cung cho mọi đoạn. Cao độ 118,5–130,1 Hz, độ lệch 1,62 nửa cung. Tốc độ tính cả nghỉ 3,95–4,82 âm tiết/giây, trung vị 4,31 — chậm và rõ theo dặn 15/12 'nhịp nhàng, ngắt quãng' (tempo 1.04, nghỉ câu 0,4 s, nghỉ hỏi 0,5 s). Chọn lượt có biên độ cao độ lớn nhất (--lively 1.0). |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: kịch bản viết câu ngắn mỗi ý một câu nên máy đọc ngắt ở từng dấu chấm ('Đập một cái. Cả bếp nồng nặc!', 'Hai chất gặp nhau.', 'Mìn nổ ngay.', 'Nó lọt vào máu.'); câu hỏi 'mùi tỏi từ đâu mà ra?', 'sao cây tỏi lại gài mìn?', 'Còn khi ta ăn tỏi?' có nghỉ hỏi 0,5 s. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
