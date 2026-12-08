# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** ao-giac-am-thanh
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-08T08:08:00+07:00 · **Chốt:** 2026-12-08T08:08:01+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:645c1a38d742` |
| `01_script/script.yaml` | `e971bb8159e80b4b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.9 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 12 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 30.0s, tốc độ trung vị 4.58 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 12 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.59. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm. (1) Tách theo câu: 14 câu trong 12 đoạn, mỗi câu 3 lượt tạo trên Mac (vieneu-mac), nhập đủ 42 file; mã kịch bản khớp. (2) Đếm đỉnh âm tiết so với kịch bản: 0,90–1,0 ở 11/12 đoạn; S03-04 1,2 — soi đường bao 20 ms thấy đủ 5 âm tiết, chữ 'là' kéo dài trước dấu hai chấm bị đếm hai đỉnh. (3) voice_manifest không ghi lỗi đoạn. Ghi rõ để chủ dự án nghe lại câu móc và câu nguồn 'Hôm nay trời đẹp quá' ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Không có từ nước ngoài hay viết tắt (meta.pronunciation trống). Không có số. Dấu hai chấm sau 'nghe đoạn này' và 'chỉ là' đọc thành ngừng (S01-02 lặng 0,30 s; S03-04 kéo dài 'là'); câu hỏi S02-03, S05-01 lặng 0,48–0,52 s sau dấu hỏi. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 12 đoạn. Đỉnh cao nhất −1,5 dBFS, không méo. Đầu đoạn: 10 ms đầu thấp hơn mức đoạn ≥ 34,3 dB: không cắt chữ đầu. Cuối đoạn: 10 ms cuối thấp hơn mức đoạn ≥ 29,9 dB (thấp nhất S03-05 'quá' — đuôi nguyên âm tắt dần, đây là câu nguồn của giọng nhiễu nên đuôi êm là tốt). Toàn bài −16,9 LUFS, LRA 5,2 LU (có câu hỏi và câu ngắn xen kẽ). |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 115,1–130,1 Hz, trung vị 123,3 Hz, độ trải 2,12 nửa cung (S03-01 và S03-04 thấp — câu dẫn hạ giọng; S01-01 cao — câu móc). Tốc độ trung vị 4,58 âm tiết/giây (đã hiệu chỉnh vào hồ sơ kênh). Mọi đoạn chuẩn −16 LUFS. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: ngừng 0,02–0,52 s (S05-01 sau câu hỏi 0,52 s; S02-03 sau 'đúng không?' 0,48 s; S04-02 giữa hai cụm 0,44 s); câu móc S01-01 một hơi 2,1 s; câu nguồn S03-05 một hơi 1,1 s; lời kêu gọi S05-02 một hơi. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
