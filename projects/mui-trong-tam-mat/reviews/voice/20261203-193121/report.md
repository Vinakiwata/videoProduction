# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** mui-trong-tam-mat
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-03T19:31:21+07:00 · **Chốt:** 2026-12-03T19:31:24+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:5701f9149345` |
| `01_script/script.yaml` | `385b3db9d294de42` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.3 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 30 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 110.3s, tốc độ trung vị 4.47 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 30 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.48. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm. (1) Tách theo câu: 43 câu trong 30 đoạn, mỗi câu 3 lượt tạo trên Mac (vieneu-mac), nhập đủ 129 file; mã kịch bản khớp. (2) Đếm đỉnh âm tiết của đoạn đã chọn so với số âm tiết kịch bản: 0,86–1,07 ở 29/30 đoạn; S06-02 0,84 (16/19 đỉnh) dài 4,39 s = 4,33 âm tiết/giây, ba lượt mỗi câu dài 0,96/1,04/1,04 s và 3,44/3,28/3,36 s đều nhau — bộ đếm gộp âm tiết đọc liền ('Như lúc này đây'), không phải sót. (3) voice_manifest không ghi lỗi đoạn. Ghi rõ để chủ dự án nghe lại câu đùa S06-02 và nhịp các câu nhử ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Không có tên nước ngoài trong lời đọc; pronunciation_applied rỗng đúng kịch bản. Mọi số viết bằng chữ ('mười tới mười lăm phần trăm'). Không ký hiệu trong lời đọc; dấu hai chấm sau 'Lý do thứ nhất/thứ hai', 'Phép thử thứ hai' đọc thành ngừng ngắn. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 30 đoạn. Đỉnh cao nhất −1,5 dBFS, không méo. Đầu đoạn: 10 ms đầu thấp hơn mức đoạn (−18,5…−14,8 dBFS RMS) ≥ 36,2 dB: không cắt chữ đầu. Cuối đoạn: 10 ms cuối thấp hơn mức đoạn ≥ 29 dB ở 29/30 đoạn; S04-01 26,9 dB — đuôi 'được' hạ dần, không cụt; timeline có nhịp thở 0,4 s sau đó. Toàn bài −16,3 LUFS, LRA 2,2 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 115,9–130,1 Hz, trung vị 125,0 Hz, độ trải 2,0 nửa cung — đồng nhất. Tốc độ 3,93–5,16 âm tiết/giây, trung vị 4,47 (đã hiệu chỉnh vào hồ sơ kênh). Mọi đoạn chuẩn −16 LUFS. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: ngừng 0,42–0,56 s ở các câu có câu nhử hay câu hỏi (S02-01 'Thấy chưa?' 0,56 s; S02-07 'Vì sao lại thế?' 0,54 s; S05-04 0,5 s; S06-03 câu hỏi bình luận 0,48 s; S03-05, S05-01/02/03, S06-01 0,42–0,44 s); câu ngắn 'Đổi mắt đi.', 'Như lúc này đây.' tách riêng tạo nhịp; lời kêu gọi S06-04 một hơi. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
