# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** dua-an-luoi
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-16T23:12:59+07:00 · **Chốt:** 2026-12-16T23:13:01+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:9e4e7a45f6b9` |
| `01_script/script.yaml` | `db9e393de80b4694` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.6 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 18 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 68.5s, tốc độ trung vị 4.62 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 18 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.64. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án nghe ở bản cuối (dặn 29/11). Kiểm bằng số đo: 32 câu trong 18 đoạn, mỗi câu 4 lượt tạo trên Mac (vieneu-mac), nhập đủ 128 file. Đếm đỉnh âm tiết so với kịch bản: 17/18 đoạn 0,88–1,04; S05-01 0,80 nhưng 2,48 s cho 10 âm tiết (4,03 âm tiết/giây, bình thường) — máy đếm gộp hai âm tiết liền, không sót chữ. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Phát âm: bromelain 'brô mê lanh' trong meta.pronunciation; không có số. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 18 đoạn. Đỉnh cao nhất −1,5 dBFS, không méo. 10 ms đầu thấp hơn mức đoạn ≥ 30 dB ở mọi đoạn; 10 ms cuối ≥ 30 dB ở 16/18 đoạn, S01-03 27,0 dB và S05-03 29,3 dB (dư âm nhỏ, không cắt chữ; bản mix có fade và nhịp thở che). Lặng giữa câu tối đa 0,42 s. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset Xuân Vĩnh +2,5 nửa cung cho mọi đoạn. Cao độ trung vị đoạn 116,8–133,3 Hz (2,3 nửa cung). Tốc độ tính cả nghỉ 4,03–5,18 âm tiết/giây, trung vị 4,62 (tempo 1,04, nghỉ câu 0,45 s, nghỉ hỏi 0,5 s). Không dùng --lively; độ to tích hợp từng đoạn −20,1 đến −15,6 LUFS, độ lệch chuẩn 1,1 LU — đều. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu, câu 10–25 âm tiết không cắt vụn; câu hỏi 'Vì sao dứa tươi làm rát…?', 'Muốn tận mắt thấy chiếc kéo ấy?', 'Còn dứa hộp?' có nghỉ hỏi 0,5 s; chuyển vấn đề có nhịp thở cảnh 1,1 s ở timeline. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
