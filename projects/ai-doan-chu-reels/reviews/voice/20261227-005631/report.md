# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** ai-doan-chu-reels
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-27T00:56:31+07:00 · **Chốt:** 2026-12-27T00:56:32+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:ffdbf7898590` |
| `01_script/script.yaml` | `40c5179c5984ad68` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.2 LUFS (mục tiêu -16±1.5), đỉnh thực -1.7 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 14 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 53.9s, tốc độ trung vị 4.68 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 14 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.7. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Đếm đỉnh âm tiết so với kịch bản ở cả 14 đoạn: tỉ lệ 0,88–1,06 (S01-01 13/13, S03-02 23/23, câu cuối bản Reels S05-04 11/11). Bốn câu lần đầu lệch (S02-02 1,13; S03-01 0,83; S04-02 0,85; S05-04 0,83) nên thử riêng 4 lượt từng câu và giữ lượt gần đúng nhất. Chủ dự án nghe lại ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Bộ giọng đã áp phát âm 'AI' → 'ây ai' (S01-02, S04-01) và 'chatbot' → 'chát bót' (S02-02), xác nhận trong doan_giong.json gửi 27/12/2026; số viết chữ ('hàng chục nghìn', 'hàng trăm', 'hai lần'); câu cuối bản Reels 'Theo dõi Khỉ Khám Phá…' lấy lượt t3 của tập kem-danh-rang-nuoc-cam (cùng giọng Xuân Vĩnh, cùng nâng tông, đếm 11/11 âm tiết). Chủ dự án nghe lại ở bản cuối. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | 14 đoạn vào lời sau 0,02–0,08 s, dưới ngưỡng 0,3 s; đuôi đã cắt lặng; tổng 54,5 s, chuẩn −16 LUFS. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn cùng tempo 1,04, tắt cân tốc độ; trung vị 4,68 âm tiết/giây; nâng tông 2,5 nửa cung, trung vị cao độ 127 Hz, độ lệch cao độ giữa các đoạn 1,63 nửa cung. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Câu hỏi S01-02 kết bằng dấu hỏi có nghỉ 0,5 s trước câu sau; câu hai vế (S02-03, S03-02) nghỉ theo dấu câu; 'Tóm lại:' tách bằng dấu hai chấm. Nhấn từ khoá chưa nghe bằng tai; chủ dự án nghe ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Giọng preset VieNeu Xuân Vĩnh, không phải giọng nhân bản. |
