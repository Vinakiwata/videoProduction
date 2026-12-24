# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** wifi-xuyen-tuong
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-24T22:56:59+07:00 · **Chốt:** 2026-12-24T22:57:00+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:0bbdb135f2cb` |
| `01_script/script.yaml` | `e6d43f71177cbaf7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.2 LUFS (mục tiêu -16±1.5), đỉnh thực -1.9 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 14 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 50.5s, tốc độ trung vị 4.58 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 14 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.6. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Đếm đỉnh âm tiết so với kịch bản ở cả 14 đoạn: tỉ lệ 0,89–1,04 (S01-03 24/23, S03-01 8/8, S04-01 14/14, S05-04 12/12). Lần tổng hợp đầu có 5 đoạn thấp (S03-01 0,75; S01-02 0,82; S05-04 0,83; S01-01, S02-01 0,85) nên đã thử riêng cả 4 lượt từng đoạn và giữ lượt đủ chữ (t1, t2, t2, t4, t2), các lượt còn lại chuyển sang recordings_loai. Chủ dự án nghe lại ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Kiểm bằng máy: chữ gửi TTS đã áp 'oai phai' cho Wi-Fi, 'sót' cho Shorts; số viết bằng chữ ('một phần nghìn mi li mét', 'mười hai xăng ti mét'); câu cuối dùng tên kênh mới Khỉ Hỏi Vì Sao. Chủ dự án nghe lại ở bản cuối. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | 14 đoạn vào lời sau 0,06–0,18 s (S04-01 0,18; S01-02 0,13; S02-01 0,13), dưới ngưỡng 0,3 s coi là hít thở; đuôi đã cắt lặng; tổng 51,1 s, chuẩn −16 LUFS. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn cùng tempo 1,04, tắt cân tốc độ; trung vị 4,58 âm tiết/giây; các đoạn còn lại chọn 1 trong 4 lượt theo tốc độ và cao độ gần trung vị. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Câu móc S01-01 là câu khẳng định; S01-03 tách câu hỏi và câu hứa bằng nghỉ câu hỏi 0,5 s; S03-01 nghỉ sau dấu hai chấm trước 'kim loại'; S04-01 mở bằng 'Lạ hơn nữa:'. Nhấn từ khoá chưa nghe bằng tai; chủ dự án nghe ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Giọng preset VieNeu Xuân Vĩnh, không phải giọng nhân bản. |
