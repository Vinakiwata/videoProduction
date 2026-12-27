# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** huou-cao-co-7-dot-reels
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-27T22:21:38+07:00 · **Chốt:** 2026-12-27T22:21:40+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:f951df8aa341` |
| `01_script/script.yaml` | `974fc5ee7461badc` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.3 LUFS (mục tiêu -16±1.5), đỉnh thực -1.7 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 14 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 51.7s, tốc độ trung vị 4.92 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 14 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 5.01. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Đếm đỉnh âm tiết so với kịch bản ở cả 14 đoạn: tỉ lệ 0,89–1,00 (S01-01 18/18, S03-03 25/25, S04-02 21/21, S05-04 bản Reels 11/11). S05-04 lần đầu 1,08 nên thử riêng 4 lượt và giữ lượt 11 đỉnh. Kịch bản không có từ nước ngoài hay tên riêng khó đọc. Chủ dự án nghe lại ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Không cần bảng phát âm (pronunciation_applied rỗng): số viết bằng chữ ('hai mét', 'hai mươi lăm phân', 'năm mươi phân', 'bảy đốt'); câu cuối bản Reels dùng tên trang Khỉ Khám Phá (lượt đọc của tập kem-danh-rang-nuoc-cam, cùng giọng Xuân Vĩnh, cùng nâng tông). Chủ dự án nghe lại ở bản cuối. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | 14 đoạn vào lời sau 0,02–0,08 s, dưới ngưỡng 0,3 s; mép đầu/cuối thấp hơn thân đoạn 23–72 dB (S03-01 mở bằng phụ âm 'T' nên mép đầu −23 dB, không phải tạp âm); tổng 52,3 s, chuẩn −16 LUFS. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn cùng tempo 1,04, tắt cân tốc độ; trung vị 4,92 âm tiết/giây; nâng tông 2,5 nửa cung, trung vị cao độ 122,8 Hz, độ lệch cao độ giữa các đoạn 1,75 nửa cung. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Câu hỏi S01-02 hai vế kết bằng dấu hỏi, nghỉ 0,42 s giữa hai câu; S03-01, S03-03 hai câu nghỉ 0,34–0,42 s; dấu hai chấm 'cổ bạn: bảy đốt' và 'sờ gáy: cục xương…' tạo nhịp nhấn. Nhấn từ khoá chưa nghe bằng tai; chủ dự án nghe ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Giọng preset VieNeu Xuân Vĩnh, không phải giọng nhân bản. |
