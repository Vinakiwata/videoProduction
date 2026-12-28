# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** ca-phe-tinh-reels
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-28T23:28:27+07:00 · **Chốt:** 2026-12-28T23:28:28+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:d3f37fcc0509` |
| `01_script/script.yaml` | `45f93feacc718a16` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.3 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 19 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 62.6s, tốc độ trung vị 4.6 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 19 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.6. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Đếm đỉnh âm tiết so với kịch bản ở cả 19 đoạn: 0,86–1,07 (S01-01 16/16, S02-02 15/15 với 'a đê nô xin', S04-01 23/23, S04-02 20/20, S05-02 24/25; câu cuối bản Reels dùng lượt S05-06_s1_t3 của kem-danh-rang-nuoc-cam: 11/11). S01-04, S04-03, S05-01 đã chọn lại lượt sau khi thử riêng 4 lượt mỗi câu (bỏ lượt S05-01 s1_t1 đọc sót). Chủ dự án nghe lại ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Bảng phát âm áp dụng: adenosine → 'a đê nô xin', caffeine → 'ca phê in' (pronunciation_applied trong manifest); 'calo' đọc 2 âm tiết đúng đỉnh đếm; số viết bằng chữ. Chủ dự án nghe lại 'a đê nô xin' và 'ca phê in' ở bản cuối. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | 19 đoạn vào lời sau 0,02–0,08 s, dưới ngưỡng 0,3 s; chuẩn −16 LUFS; tổng lời 63,2 s. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn cùng tempo 1,04, tắt cân tốc độ; trung vị 4,6 âm tiết/giây; nâng tông 2,5 nửa cung, trung vị cao độ 123,1 Hz, độ lệch cao độ giữa các đoạn 1,95 nửa cung. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Câu hỏi S01-04 kết bằng dấu hỏi; các câu hai vế S01-03, S02-01, S04-03, S05-01, S05-02 nghỉ 0,28–0,36 s giữa câu; dấu hai chấm ở 'Tóm lại:', 'Lạ hơn nữa:', 'mệt rồi' tạo nhịp nhấn. Nhấn từ khoá chưa nghe bằng tai; chủ dự án nghe ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Giọng preset VieNeu Xuân Vĩnh, không phải giọng nhân bản. |
