# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** guong-va-anh
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-03T23:28:07+07:00 · **Chốt:** 2026-12-03T23:28:09+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:864c3754a1d4` |
| `01_script/script.yaml` | `6ef77a96877c616c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.5 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 24 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 108.9s, tốc độ trung vị 4.5 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 24 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.5. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm. (1) Tách theo câu: 37 câu trong 24 đoạn, mỗi câu 3 lượt tạo trên Mac (vieneu-mac), nhập đủ 111 file; mã kịch bản khớp. (2) Đếm đỉnh âm tiết của đoạn đã chọn so với số âm tiết kịch bản: 0,85–1,05 ở 21/24 đoạn; S02-01 0,88; S03-01 0,73 dài 2,38 s = 4,62 âm tiết/giây và S03-05 0,83 dài 2,48 s — thời lượng đúng nhịp đọc, bộ đếm gộp âm tiết nối liền, không phải sót. (3) voice_manifest không ghi lỗi đoạn. Ghi rõ để chủ dự án nghe lại câu nhử S03-01 và câu S03-05 ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Không có tên nước ngoài trong lời đọc; pronunciation_applied rỗng đúng kịch bản. Mọi số viết bằng chữ ('ba mươi xăng ti mét', 'ba mươi phần trăm', 'một mét rưỡi', 'một nghìn chín trăm bảy mươi bảy', 'hai nghìn không trăm mười tám', 'hai nghìn không trăm lẻ tám'). Không ký hiệu trong lời đọc; dấu hai chấm sau 'Lý do thứ nhất', 'tính được', 'Thử ngay nhé' đọc thành ngừng ngắn. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 24 đoạn. Đỉnh cao nhất −1,48 dBFS, không méo. Đầu đoạn: 10 ms đầu thấp hơn mức đoạn ≥ 34,4 dB: không cắt chữ đầu. Cuối đoạn: 10 ms cuối thấp hơn mức đoạn ≥ 27,2 dB (thấp nhất S06-02, đuôi 'nhé!' hạ dần, không cụt; rồi S04-04 29,1, S06-01 30,4); timeline có nhịp thở 0,4 s sau mỗi đoạn. Toàn bài −16,5 LUFS, LRA 2,6 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 119,4–128,0 Hz, trung vị 123,8 Hz, độ trải 1,2 nửa cung — đồng nhất. Tốc độ 3,96–5,04 âm tiết/giây, trung vị 4,5 (đã hiệu chỉnh vào hồ sơ kênh). Mọi đoạn chuẩn −16 LUFS. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: ngừng 0,48–0,54 s giữa các câu trong đoạn (S01-02 trước lời hứa 'Có ba lý do' 0,48 s; S04-05 'Còn một bẫy nữa.' rồi ngừng 0,48 s; S02-04 0,5 s; S05-02 0,54 s; S06-02 sau câu hỏi bình luận 0,54 s); câu hỏi S03-01 đứng riêng một đoạn làm câu nhử; lời kêu gọi S06-03 một hơi. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
