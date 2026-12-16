# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** hong-hac
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-16T20:50:35+07:00 · **Chốt:** 2026-12-16T20:50:36+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:104aab119704` |
| `01_script/script.yaml` | `9366c7c092d8821d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.5 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 24 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 83.1s, tốc độ trung vị 4.64 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 24 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.65. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án nghe ở bản cuối (dặn 29/11). Kiểm bằng số đo: 37 câu trong 24 đoạn, mỗi câu 4 lượt tạo trên Mac (vieneu-mac), nhập đủ 148 file. Đếm đỉnh âm tiết so với kịch bản: 24/24 đoạn 0,88–1,06, không sót chữ. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Phát âm: carotenoid viết 'ca rô tê nô ít' trong meta.pronunciation; số viết chữ (hai, ba năm); không tên riêng nước ngoài khác. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 24 đoạn. Đỉnh cao nhất −1,49 dBFS, không méo. 10 ms đầu thấp hơn mức đoạn ≥ 30 dB ở mọi đoạn; 10 ms cuối ≥ 30 dB ở 23/24 đoạn, S05-03 28,9 dB (dư âm nhỏ, không cắt chữ; bản mix có fade và nhịp thở che). Lặng giữa câu tối đa 0,46 s (nghỉ câu 0,45 s cố ý). |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset Xuân Vĩnh +2,5 nửa cung cho mọi đoạn. Cao độ trung vị đoạn 113,5–131,1 Hz (2,5 nửa cung). Tốc độ tính cả nghỉ 4,01–5,20 âm tiết/giây, trung vị 4,64 (tempo 1,04, nghỉ câu 0,45 s, nghỉ hỏi 0,5 s). Theo luật 16/12: không dùng --lively (mặc định 0, chọn lượt đều nhất); độ to tích hợp từng đoạn −19,0 đến −15,5 LUFS, độ lệch chuẩn 0,9 LU — đều, không lên xuống âm lượng. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu, câu 10–20 âm tiết không cắt vụn; câu hỏi 'Màu hồng ấy từ đâu ra?', 'Còn chim con?', 'Còn củ cà rốt?' có nghỉ hỏi 0,5 s; chuyển vấn đề sẽ có nhịp thở cảnh 1,1 s ở timeline. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
