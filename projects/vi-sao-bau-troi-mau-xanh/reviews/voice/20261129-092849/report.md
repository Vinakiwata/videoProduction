# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** vi-sao-bau-troi-mau-xanh
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-11-29T09:28:49+07:00 · **Chốt:** 2026-11-29T09:41:22+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:edb681454216` |
| `01_script/script.yaml` | `50cbbbc4408e90a9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.1 LUFS (mục tiêu -16±1.5), đỉnh thực -1.4 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 12 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 44.9s, tốc độ trung vị 4.42 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 12 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.52. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án nghe voice_full.wav (bau_troi_giong_v1.wav, 46,7 giây) ngày 29/11/2026 và trả lời 'Đúng, sạch, đồng nhất'. Đối chiếu đo đạc: 16 câu đúng danh sách bộ giọng (văn bản đã đọc khớp script, VOI-A03); thời lượng từng đoạn khớp số âm tiết (4,15–4,97 âm tiết/giây, không đoạn nào ngắn bất thường cho thấy đọc sót). |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Chủ dự án nghe voice_full.wav (bau_troi_giong_v1.wav, 46,7 giây) ngày 29/11/2026 và trả lời 'Đúng, sạch, đồng nhất'. Kịch bản không có tên riêng, số, viết tắt hay từ nước ngoài trong lời đọc ('nitơ, ôxy' chỉ nằm trong mô tả hình); không cần từ điển phát âm. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Chủ dự án nghe voice_full.wav (bau_troi_giong_v1.wav, 46,7 giây) ngày 29/11/2026 và trả lời 'Đúng, sạch, đồng nhất'. Đo: đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35 giây, lặng giữa câu 0,04–0,58 giây (VOI-A02/A04 đạt); chuẩn −16 LUFS; mỗi lượt đã cắt lặng và chọn lượt tốt nhất trong 3. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Chủ dự án nghe voice_full.wav (bau_troi_giong_v1.wav, 46,7 giây) ngày 29/11/2026 và trả lời 'Đúng, sạch, đồng nhất'. Đo: cao độ trung vị 121,2 Hz, độ lệch giữa các đoạn 1,9 nửa cung (cân tốc độ ±12%), tốc độ trung vị 4,42 âm tiết/giây; cùng preset Xuân Vĩnh +2,5 nửa cung như video trước. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Chủ dự án nghe voice_full.wav (bau_troi_giong_v1.wav, 46,7 giây) ngày 29/11/2026 và trả lời 'Đúng, sạch, đồng nhất'. Câu hỏi S01-01 'Màu xanh ấy từ đâu ra?' và câu cảm 'Vì thế, bầu trời màu xanh!' có khoảng ngắt riêng (tách câu, lặng sau câu hỏi 0,55 giây); câu dài S03-03, S04-01 ngắt đúng dấu phẩy. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn Xuân Vĩnh của VieNeu-TTS v3 Turbo (BRF-A03), không nhân bản giọng người thật. |
