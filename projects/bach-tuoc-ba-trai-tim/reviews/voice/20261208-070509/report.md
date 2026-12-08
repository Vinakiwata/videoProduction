# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** bach-tuoc-ba-trai-tim
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-08T07:05:09+07:00 · **Chốt:** 2026-12-08T07:05:10+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:9d76bba9a6cd` |
| `01_script/script.yaml` | `a8dc5574c4fab8c2` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.6 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 13 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 43.0s, tốc độ trung vị 4.72 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 13 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.72. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm. (1) Tách theo câu: 14 câu trong 13 đoạn, mỗi câu 3 lượt tạo trên Mac (vieneu-mac), nhập đủ 42 file; mã kịch bản khớp. (2) Đếm đỉnh âm tiết của đoạn đã chọn so với số âm tiết kịch bản: 0,91–1,06 ở 13/13 đoạn — không sót, không lặp chữ. (3) voice_manifest không ghi lỗi đoạn. Ghi rõ để chủ dự án nghe lại câu móc S01-01 ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Không có từ nước ngoài hay viết tắt trong lời (meta.pronunciation trống, pronunciation_applied {}). Mọi số viết bằng chữ ('ba trái tim', 'bốn ngăn', 'hai lá mang', 'một con số'); 'ô xy' viết theo cách đọc. Dấu hai chấm sau 'Lạ hơn nữa' đọc thành ngừng ngắn. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 13 đoạn. Đỉnh cao nhất −1,49 dBFS, không méo. Đầu đoạn: 10 ms đầu thấp hơn mức đoạn ≥ 41,2 dB: không cắt chữ đầu. Cuối đoạn: 10 ms cuối thấp hơn mức đoạn ≥ 28,2 dB (thấp nhất S05-02 'nhé' và S04-03 'màu' — đuôi nguyên âm tắt dần, trail 0,06–0,08 s, không cụt); timeline có nhịp thở 0,4 s sau mỗi đoạn. Toàn bài −16,6 LUFS, LRA 2,0 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 118,5–127,0 Hz ở 12/13 đoạn; S04-01 'Còn máu xanh là nhờ đồng.' 111,5 Hz (câu chuyển ý 6 âm tiết hạ giọng cuối câu), nên độ trải cả bài 2,25 nửa cung; trung vị 124,5 Hz. Tốc độ 4,24–5,24 âm tiết/giây, trung vị 4,72 (đã hiệu chỉnh vào hồ sơ kênh). Mọi đoạn chuẩn −16 LUFS. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: ngừng 0,14–0,48 s giữa các cụm (S05-01 sau câu hỏi 'bạn muốn có mấy trái tim?' 0,48 s; S03-01 sau 'Khi bơi,' và 'phun nước,' 0,44 s; S04-03 giữa ba cụm 0,30 s); câu móc S01-01 một hơi 2,2 s, câu ngắn S04-01 một hơi; lời kêu gọi S05-02 một hơi. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
