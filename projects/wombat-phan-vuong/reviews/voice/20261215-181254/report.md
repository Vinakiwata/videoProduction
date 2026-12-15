# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** wombat-phan-vuong
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-15T18:12:54+07:00 · **Chốt:** 2026-12-15T18:12:56+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:0dc69f5106d4` |
| `01_script/script.yaml` | `9a38f5b80c9da8fe` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -17.0 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 13 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 45.7s, tốc độ trung vị 4.55 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 13 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.55. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án nghe ở bản cuối (dặn 29/11). Kiểm bằng số đo: 26 câu trong 13 đoạn, mỗi câu 4 lượt tạo trên Mac (vieneu-mac), nhập đủ 104 file. Đếm đỉnh âm tiết so với kịch bản: 12/13 đoạn 0,85–1,12; S01-03 0,75 (12 âm tiết đo được 9 đỉnh do 'mềm và tròn' nối liền), thời lượng 2,64 s đúng 4,55 âm tiết/giây nên không sót chữ. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Tên nước ngoài duy nhất 'wombat' khai phát âm 'om bát' (pronunciation_applied). Số viết bằng chữ ('hai', 'ba', 'cả trăm', 'gấp đôi', 'gấp bốn'). |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 13 đoạn. Đỉnh cao nhất −1,5 dBFS, không méo. 10 ms đầu thấp hơn mức đoạn ≥ 35,4 dB. 10 ms cuối: 7 đoạn ≥ 30 dB; S02-01, S02-02, S03-01, S04-02 thấp hơn 28–30 dB; S03-02 17,3 dB và S05-04 25,9 dB — đường bao 20 ms cho thấy lời đã tắt xuống −49…−52 dBFS, chỉ còn một gợn nhỏ −44 dBFS ở 20 ms cuối (dư âm xử lý tempo), không cắt chữ; bản mix có fade và nhịp thở che phần này. Lặng giữa câu tối đa 0,36 s. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset Xuân Vĩnh +2,5 nửa cung cho mọi đoạn. Cao độ 122,6–135,6 Hz, trung vị 127 Hz, độ lệch 1,74 nửa cung. Tốc độ 4,01–5,10 âm tiết/giây, trung vị 4,55, đúng nhịp chậm chủ dự án chốt (tempo 1.07, nghỉ câu 0,3 s, nghỉ hỏi 0,4 s). Chọn lượt có biên độ cao độ lớn nhất (--lively 1.0) để giọng lên xuống, nhấn nhá. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: ngừng sau câu chấm/hỏi ở mọi đoạn nhiều câu (S01-03 sau 'mềm và tròn.', S02-01 sau 'chăng?' và trước 'Không!', S03-02, S04-02, S05-01). Câu hỏi 'Làm sao lại ra được góc vuông?' và 'Lỗ ra hình vuông chăng?' có nghỉ hỏi 0,4 s. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
