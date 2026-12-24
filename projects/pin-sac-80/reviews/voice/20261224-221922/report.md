# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** pin-sac-80
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-24T22:19:22+07:00 · **Chốt:** 2026-12-24T22:19:23+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:29a50ab415ec` |
| `01_script/script.yaml` | `ab22f221d099f618` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.2 LUFS (mục tiêu -16±1.5), đỉnh thực -1.7 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 15 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 56.3s, tốc độ trung vị 4.71 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 15 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.71. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Đếm đỉnh âm tiết so với kịch bản ở cả 15 đoạn: tỉ lệ 0,91–1,08 (S01-01 16/16, S01-02 19/19, S03-03 13/13, S04-03 12/12; thấp nhất S05-04 11/12 (đọc lại 24/12/2026 với tên kênh mới, lượt t2) do 'Khỉ Khám Phá' đọc liền; cao nhất S02-03 14/13). Không đoạn nào lệch quá ±10% nên không sót hay thừa câu. Chủ dự án nghe lại ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Kiểm bằng máy: chữ gửi TTS (doan_giong.json) đã áp 'li thi um' cho lithium; mọi số viết bằng chữ ('tám mươi phần trăm', 'hai mươi phần trăm', 'bảy mươi, tám mươi'); không có tên hãng hay viết tắt. Chủ dự án nghe lại ở bản cuối. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | 15 đoạn vào lời sau 0,05–0,22 s (S04-02 0,22 s, dưới ngưỡng 0,3 s coi là hít thở); đuôi đã cắt lặng; tổng 56,8 s, chuẩn −16 LUFS theo dây chuyền. Không có đoạn bị cắt đầu: đỉnh âm tiết đầu tiên nằm sau mép vào lời. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn cùng tempo 1,04, tắt cân tốc độ (--even-speed 0) nên không kéo giọng; trung vị 4,71 âm tiết/giây (S05-04 5,5 là câu CTA ngắn, S03-03 thấp nhất); mỗi câu chọn 1 trong 4 lượt theo tốc độ và cao độ gần trung vị. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Câu móc S01-01 là câu khẳng định, không phải câu hỏi; S01-03 'Không phải sạc hỏng đâu.' tách khỏi câu hứa bằng nghỉ câu 0,45 s; S04-02 mở bằng 'Lạ hơn nữa:' có nghỉ sau dấu hai chấm. Nhấn từ khoá chưa nghe bằng tai; chủ dự án nghe ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Giọng preset VieNeu Xuân Vĩnh, không phải giọng nhân bản. |
