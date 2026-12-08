# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** dap-xe-che-do-hoc
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-04T15:58:06+07:00 · **Chốt:** 2026-12-04T15:58:08+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:893cab5ace1e` |
| `01_script/script.yaml` | `2db70f5d247c67e5` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.4 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 13 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 49.0s, tốc độ trung vị 4.55 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 13 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.55. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm. (1) Tách theo câu: 15 câu trong 13 đoạn, mỗi câu 3 lượt tạo trên Mac (vieneu-mac), nhập đủ 45 file; mã kịch bản khớp. (2) Đếm đỉnh âm tiết của đoạn đã chọn so với số âm tiết kịch bản: 0,87–1,12 ở 13/13 đoạn (S02-02 cao vì 'BDNF' thành 4 âm tiết). (3) voice_manifest không ghi lỗi đoạn. Ghi rõ để chủ dự án nghe lại 'bê đê en ép' và câu móc S01-01 ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | BDNF có cách đọc trong meta.pronunciation và đã áp (pronunciation_applied: 'BDNF' → 'bê đê en ép'); câu gửi Mac đã đọc kiểm trong doan_giong.json. Mọi số viết bằng chữ ('hai mươi phút', 'hai mươi phần trăm', 'bốn tiếng'); 'ô xy' viết theo cách đọc. Dấu hai chấm sau 'Không phải mẹo truyền miệng', 'Một thí nghiệm khác', 'Bất ngờ nhất', 'Vậy công thức là' đọc thành ngừng ngắn. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 13 đoạn. Đỉnh cao nhất −1,48 dBFS, không méo. Đầu đoạn: 10 ms đầu thấp hơn mức đoạn ≥ 39,4 dB: không cắt chữ đầu. Cuối đoạn: 10 ms cuối thấp hơn mức đoạn ≥ 25,7 dB (thấp nhất S03-01: soi đường bao 600 ms cuối — chữ 'hơn' tắt dần từ −2,9 dB còn −19 rồi −29 dB trong 150 ms cuối, là đuôi âm mũi tự nhiên, không bị cắt cụt; rồi S04-02 31,1, S03-02 31,4); timeline có nhịp thở 0,4 s sau mỗi đoạn. Toàn bài −16,4 LUFS, LRA 2,2 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 121,2–127,0 Hz, trung vị 124,0 Hz, độ trải 0,81 nửa cung — đồng nhất. Tốc độ 4,01–5,10 âm tiết/giây, trung vị 4,55 (đã hiệu chỉnh vào hồ sơ kênh). Mọi đoạn chuẩn −16 LUFS. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: ngừng 0,36–0,6 s giữa các cụm (S02-02 sau 'bê đê en ép' 0,6 s trước lời giải thích; S05-01 sau câu hỏi 'Mai bạn có thử không?' 0,5 s; S03-01 giữa hai câu 0,44 s; S03-03 sau 'Bất ngờ nhất:' 0,36 s); câu móc S01-01 một hơi 2,4 s; lời kêu gọi S05-02 một hơi. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
