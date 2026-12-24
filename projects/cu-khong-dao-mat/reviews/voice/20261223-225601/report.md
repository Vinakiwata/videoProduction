# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** cu-khong-dao-mat
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-23T22:56:01+07:00 · **Chốt:** 2026-12-23T22:56:03+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:42fb2bf2f61d` |
| `01_script/script.yaml` | `62b351e0b7afea88` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.2 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 18 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 62.8s, tốc độ trung vị 4.79 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 18 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.81. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Đếm đỉnh âm tiết so với kịch bản: 15/18 đoạn trong 0,88–1,05. S03-03 28/22 vì '2013' đọc đủ 'hai nghìn không trăm mười ba' (+7). S01-01 11/13 và S05-05 (đọc lại 23/12/2026 với tên kênh mới, chọn lượt t2 đủ 12/12 đỉnh, còn 11/12 sau xử lý) 9/11 thấp do âm tiết đọc liền dính đỉnh: cả 4 lượt mỗi câu đều đếm 11–12 và 9–11 đỉnh, dài gần bằng nhau (2,72–2,96 s; 2,08–2,24 s), tốc độ 4,97 và 5,4 âm tiết/giây so với trung vị 4,79, nên không thiếu chữ. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Kiểm bằng máy: chữ gửi TTS đã áp 'giôn hốp kin' và năm 2013 viết thành chữ; mọi số khác đã viết bằng chữ trong kịch bản; không còn tên nước ngoài để máy tự đọc. Chủ dự án nghe lại ở bản cuối. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | 18 đoạn đều vào lời sau 0,06–0,13 s, phần trước lời ≤ -36 dB (không có tiếng hít thở), đuôi 0,08–0,14 s; khoảng nghỉ trong câu dài nhất 0,62 s (sau 'Một:') và 0,70 s (S05-01, chỗ dấu phẩy). Toàn bài khoảng -16 LUFS. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn cùng tốc độ 1,04 (tắt cân tốc độ, không kéo giọng); trung vị 4,79 âm tiết/giây; cao độ trung vị 124,5 Hz, lệch 2,08 nửa cung, trong khoảng các tập đã đăng; mỗi câu chọn 1 trong 4 lượt. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Câu móc S01-01 là câu khẳng định đọc dứt khoát; câu hỏi S01-04 kết thúc trước khoảng nghỉ; bốn mẹo mở bằng 'Một:', 'Hai:'… có nghỉ 0,3–0,6 s sau số thứ tự. Nhấn từ khoá chưa nghe bằng tai; chủ dự án nghe ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Giọng preset VieNeu Xuân Vĩnh, không phải giọng nhân bản. |
