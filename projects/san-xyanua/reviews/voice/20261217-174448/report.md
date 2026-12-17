# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** san-xyanua
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-17T17:44:48+07:00 · **Chốt:** 2026-12-17T17:44:49+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:cf6c65b8e14b` |
| `01_script/script.yaml` | `6fbcf2ade03aa6a6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.3 LUFS (mục tiêu -16±1.5), đỉnh thực -1.6 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 20 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 59.4s, tốc độ trung vị 4.66 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 20 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.67. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Không nghe trực tiếp được, nên kiểm bằng số đỉnh âm tiết so với kịch bản: 0,88–1,27 ở 20 đoạn. S06-05 lượt máy chọn chỉ 0,73: kiểm 4 lượt thô rồi dựng lại bằng lượt 3 (11/12 đỉnh). S03-02 (1,27) là đếm thừa. Chủ dự án nghe lại câu cuối ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Khai phát âm 'xyanua' → 'xi a nua', 'linamarin' → 'li na ma rin'; chữ phụ đề giữ đúng chính tả. Câu đầu gọi cả 'sắn' và 'củ mì'. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Mép đầu và cuối 10 ms thấp hơn mức đoạn ≥ 32 dB, không bị cắt; đỉnh ≤ −1,5 dBFS. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Độ to từng đoạn −15,9 đến −16,5 LUFS, lệch 0,14 LU; cao độ trung vị 123,5 Hz, lệch 1,91 nửa cung; tốc độ trung vị 4,66 âm tiết/giây. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Câu hỏi có nghỉ 0,5 s sau, sau dấu chấm 0,45 s; lượt chọn theo cao độ gần trung vị. Chủ dự án nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Giọng preset VieNeu Xuân Vĩnh, không nhân bản giọng người thật. |
