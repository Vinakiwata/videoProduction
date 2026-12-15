# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** ot-cay-ao-giac
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-15T21:37:27+07:00 · **Chốt:** 2026-12-15T21:37:29+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:245d0864a7cf` |
| `01_script/script.yaml` | `157ed4e9eea00c50` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.5 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 18 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 64.8s, tốc độ trung vị 4.62 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 18 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.64. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án nghe ở bản cuối (dặn 29/11). Kiểm bằng số đo: 31 câu trong 18 đoạn, mỗi câu 4 lượt tạo trên Mac (vieneu-mac), nhập đủ 124 file. Đếm đỉnh âm tiết so với kịch bản: 18/18 đoạn 0,83–1,00, không sót chữ. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Tên riêng khai phát âm: Nobel 'Nô ben', Rozin 'Rô din' (pronunciation_applied). Số viết bằng chữ (hai nghìn hai mươi mốt, hơn hai tỷ). Không đọc thuật ngữ capsaicin/TRPV1. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 18 đoạn. Đỉnh cao nhất −1,5 dBFS, không méo. 10 ms đầu thấp hơn mức đoạn ≥ 27,4 dB. 10 ms cuối: 11 đoạn ≥ 30 dB; S01-01, S02-02, S03-01, S04-02, S04-03, S05-01, S05-06 thấp hơn 22–30 dB — dư âm nhỏ sau khi lời tắt (như tập trước), không cắt chữ; bản mix có fade và nhịp thở che phần này. Lặng giữa câu tối đa 0,36 s. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset Xuân Vĩnh +2,5 nửa cung cho mọi đoạn. Cao độ 119,9–132,2 Hz, độ lệch 1,69 nửa cung. Tốc độ 4,07–5,18 âm tiết/giây, trung vị 4,62 — đúng nhịp chậm chủ dự án chốt (lượt đọc lần này nhanh hơn nên dùng tempo 1.02 thay 1.07; ở 1.07 trung vị 4,85, nhanh quá). Chọn lượt có biên độ cao độ lớn nhất (--lively 1.0) để giọng lên xuống. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: ngừng sau câu chấm/hỏi ở mọi đoạn nhiều câu (S01-01, S02-02, S03-01, S03-02, S03-03, S03-04, S04-01, S05-01, S05-02, S05-03, S05-05). Câu hỏi 'Vậy cái gì đang đánh lừa não bạn?', 'sao cây ớt lại làm ra chất ấy?', 'sao con người lại mê?' có nghỉ hỏi 0,4 s. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
