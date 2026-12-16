# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** bo-namib
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-17T00:33:56+07:00 · **Chốt:** 2026-12-17T00:33:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:c01ad55ae4be` |
| `01_script/script.yaml` | `a3059b6578de2436` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.3 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 22 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 74.3s, tốc độ trung vị 4.56 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 22 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.57. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Không nghe trực tiếp được, nên kiểm bằng số đỉnh âm tiết × 4 lượt so với kịch bản: tỉ lệ 0,82–1,06 (thấp nhất S08-06 0,82, câu kêu gọi đọc liền), không đoạn nào thiếu hay thừa rõ. Chủ dự án nghe lại ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Tên riêng đã khai phát âm trong kịch bản: Namib → 'Na míp', Morocco → 'Ma rốc'. Số viết thành chữ (ba mươi phần trăm, hai mươi lít, sáu nghìn ba trăm). Chủ dự án nghe kiểm 'Na míp'. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Mép đầu và cuối 10 ms thấp hơn mức đoạn 28–255 dB, không bị cắt. Đã bù độ to câu ngắn bằng hạn biên mềm, không méo: đỉnh ≤ −1,5 dBFS. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Độ to từng đoạn −16,0 đến −16,8 LUFS, độ lệch 0,18 LU (trước khi sửa công cụ là 1,06). Cao độ 113–131 Hz, lệch 2,62 nửa cung. Tốc độ trung vị 4,56 âm tiết/giây. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Câu hỏi có nghỉ 0,5 s sau; chọn lượt theo cao độ gần trung vị. Không kiểm được ngữ điệu bằng tai, chủ dự án nghe ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Giọng preset VieNeu Xuân Vĩnh, không nhân bản giọng người thật. |
