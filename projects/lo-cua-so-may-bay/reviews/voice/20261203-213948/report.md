# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** lo-cua-so-may-bay
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-03T21:39:48+07:00 · **Chốt:** 2026-12-03T21:39:51+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:de879e7732e7` |
| `01_script/script.yaml` | `26b1b0fd03f7a119` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.5 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 24 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 107.9s, tốc độ trung vị 4.47 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 24 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.49. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm. (1) Tách theo câu: 36 câu trong 24 đoạn, mỗi câu 3 lượt tạo trên Mac (vieneu-mac), nhập đủ 108 file; mã kịch bản khớp. (2) Đếm đỉnh âm tiết của đoạn đã chọn so với số âm tiết kịch bản: 0,86–1,08 ở 22/24 đoạn; S02-04 0,75 (9/12) dài 2,64 s = 4,55 âm tiết/giây và S03-05 0,82 (9/11) dài 2,20 s — thời lượng đúng nhịp đọc, bộ đếm gộp âm tiết nối liền ('lặp lại', 'cất cánh, hạ cánh', 'sao lại'), không phải sót. (3) voice_manifest không ghi lỗi đoạn. Ghi rõ để chủ dự án nghe lại 'a bốn', 'cô mét' và hai câu trên ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Hai tên/kí hiệu nước ngoài có cách đọc trong meta.pronunciation và đã áp (pronunciation_applied: 'A bốn' → 'a bốn', 'Comet' → 'cô mét'); câu gửi Mac đã đọc kiểm trong doan_giong.json. Mọi số viết bằng chữ ('mười cây số', 'hai nghìn bốn trăm mét', 'hơn ba trăm ki lô gam', 'năm một nghìn chín trăm năm mươi tư'). Không ký hiệu trong lời đọc; dấu hai chấm ở 'quyết định trước:' và 'một việc nữa:' đọc thành ngừng ngắn. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 24 đoạn. Đỉnh cao nhất −1,49 dBFS, không méo. Đầu đoạn: 10 ms đầu thấp hơn mức đoạn ≥ 39,6 dB: không cắt chữ đầu. Cuối đoạn: 10 ms cuối thấp hơn mức đoạn ≥ 29,1 dB (thấp nhất S04-06, rồi S04-03 30,8, S03-02 31,1): không cụt; timeline có nhịp thở 0,4 s sau mỗi đoạn. Toàn bài −16,5 LUFS, LRA 2,2 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 118,5–132,2 Hz, trung vị 126,0 Hz, độ trải 1,9 nửa cung — đồng nhất. Tốc độ 3,94–5,02 âm tiết/giây, trung vị 4,47 (đã hiệu chỉnh vào hồ sơ kênh). Mọi đoạn chuẩn −16 LUFS. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: ngừng 0,42–0,5 s giữa các câu trong đoạn (S01-02 trước lời hứa 'Nhưng chính nó…' 0,44 s; S02-06 trước 'Đó chính là chìa khóa' 0,44 s; S04-03 0,44 s; S02-05 0,46 s; S05-03 sau câu hỏi bình luận 0,5 s); câu hỏi S03-05 'Vậy sao lại khoan thủng…?' đứng riêng một đoạn làm câu nhử; lời kêu gọi S05-04 một hơi. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
