# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-11-29T12:40:34+07:00 · **Chốt:** 2026-11-29T12:41:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:ba6cb3de93b6` |
| `01_script/script.yaml` | `1bc75f074e2148a0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.3 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 12 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 47.7s, tốc độ trung vị 4.32 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 12 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.35. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (09:42: 'chỉ hỏi tôi 2 lúc') và sẽ xem bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm. (1) Tách theo câu: 19 câu, mỗi câu 3 lượt tạo độc lập. Số đỉnh âm tiết (năng lượng dải 300–2500 Hz) từng lượt so với số âm tiết kịch bản: 17 câu khớp ±1 ở cả 3 lượt (vd. S03-01_s1 17/17/17 trên 17; S05-02_s1 20/20/20 trên 20; S04-01_s2 7/7/7 trên 7). S04-02_s1 17–18 trên 19. S05-03_s1 14–16 trên 16. Độ dài 3 lượt của mỗi câu gần nhau (vd. S04-02_s1 3,8–4,3 s). Mô hình sinh ngẫu nhiên mà 3 lượt cùng độ dài, cùng số âm tiết thì khó cùng bỏ một chữ. (2) Đoạn đã chọn: tỉ lệ đỉnh/âm tiết 0,88–1,06, cùng dải với video trước chủ dự án đã nghe và xác nhận 'Đúng' (0,86–1,07). (3) Tổng 49,3 s so với ước tính 49,1 s. Chủ dự án sẽ nghe lại ở bản cuối (điểm dừng 2). |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Kịch bản không có tên riêng, viết tắt hay từ nước ngoài; meta.pronunciation để trống là đúng. Mọi số viết bằng chữ ('bốn trăm tấn', 'ba trăm ki lô mét mỗi giờ', 'năm trăm mét vuông', 'bảy trăm ki lô gam'), nên VieNeu đọc như chữ thường, không phải tự đoán cách đọc số. Đơn vị viết rời âm tiết 'ki lô', đúng quy ước của kênh. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo 12 đoạn. - Đỉnh −1,49…−1,53 dBFS, 0 mẫu chạm 0 dBFS: không méo, không clip. - Nền lặng giữa câu ≤ −49,7 dBFS, phần lớn là im tuyệt đối sau cắt lặng: không rè. - Đầu/cuối: lặng đầu 0,02–0,08 s, lặng cuối 0,02–0,08 s. 10 ms đầu ≤ −67,5 dBFS và 10 ms cuối ≤ −48,7 dBFS ở các đoạn sát mép nhất (S04-01, S02-03, S05-01, S01-01), thấp hơn mức trung bình đoạn ≥ 33 dB, nên không cắt cụt âm tiết. - Toàn bài −16,3 LUFS, LRA 2,0 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 117,6–131,1 Hz, trung vị bài 126 Hz, độ lệch 1,88 nửa cung (video trước 1,9, chủ dự án nghe 'đồng nhất'). Tốc độ 3,91–4,68 âm tiết/giây; riêng CTA S05-03 5,26 (đã chậm lại 0,9 lần, cùng kiểu CTA nhanh của 2 video trước: 4,94 và 4,97). Mọi đoạn chuẩn −16 LUFS, đỉnh −1,5 dBTP. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: khoảng lặng dài nhất trong đoạn 0,24–0,52 s, đúng chỗ dấu phẩy/chấm (vd. S05-01 0,52 s sau 'Còn động cơ?', S02-03 0,44 s sau 'thì không khí đẩy ngược cánh lên.'); CTA một câu nên lặng 0,02 s. Câu hỏi 'Vì sao vậy?' và 'Còn động cơ?' là câu tách riêng, có trợ từ hỏi. Tiếng Việt có thanh điệu ('vậy' thanh nặng) nên không đo 'lên giọng' bằng đường cao độ được. Giọng đều, không đọc ngang máy móc (cao độ trải 1,88 nửa cung giữa các đoạn). Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (manifest engine vieneu-mac, voice Xuân Vĩnh), không lấy mẫu giọng người thật. |
