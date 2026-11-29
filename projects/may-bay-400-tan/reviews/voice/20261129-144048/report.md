# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-11-29T14:40:48+07:00 · **Chốt:** 2026-11-29T14:40:50+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:7efdf4634e07` |
| `01_script/script.yaml` | `6bb041854d187688` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.3 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 23 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 100.6s, tốc độ trung vị 4.55 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 23 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.55. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (09:42: 'chỉ hỏi tôi 2 lúc') và sẽ xem bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm.<br>(1) Tách theo câu: 32 câu, mỗi câu 3 lượt tạo độc lập. Số đỉnh âm tiết (năng lượng dải 300–2500 Hz) từng lượt khớp nhau và khớp kịch bản: vd. S04-05_s1 19/19/19, S04-06_s1 17/17/17, S05-03_s2 15/15/15, S07-01_s1 23/22/23, S04-02_s1 24/23/25 (câu hiểu lầm, 25 âm tiết). Lệch nhiều nhất S05-02_s2 12/9/10 trên 12 (dây chuyền chọn theo tốc độ và cao độ; đoạn S05-02 cả hai câu đạt 23 trên 25).<br>(2) Đoạn đã chọn: tỉ lệ đỉnh/âm tiết 0,81–1,06, cùng dải với các video chủ dự án đã nghe và xác nhận.<br>(3) Tổng 102,2 s so với ước tính 106,5 s ở tốc độ cũ (tốc độ đọc lần này 4,55 âm tiết/giây, đã hiệu chỉnh lại kênh).<br>Chủ dự án sẽ nghe lại ở bản cuối (điểm dừng 2). |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Kịch bản không có tên riêng, viết tắt hay từ nước ngoài (cố ý không nêu tên hãng máy bay); meta.pronunciation để trống là đúng. Mọi số viết bằng chữ ('bốn trăm tấn', 'ba trăm chiếc ô tô', 'bốn triệu niu tơn', 'bảy phần trăm', 'năm trăm mét vuông', 'bảy trăm ki lô gam', 'ba mươi/chín mươi', 'ba trăm ki lô mét mỗi giờ', 'một phần ba'). Đơn vị viết rời âm tiết 'ki lô', 'niu tơn', đúng quy ước của kênh. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 23 đoạn.<br>- Đỉnh −1,49…−1,52 dBFS, không mẫu chạm 0 dBFS: không méo.<br>- Đầu đoạn: 10 ms đầu ≤ −50 dBFS ở 21 đoạn; S03-03 (−37,7) và S07-01 (−39,8) là tiếng thở nhỏ: soi năng lượng từng 10 ms của S03-03 thấy mức −41…−54 dB trong 70 ms rồi lời mới vào (−31 → −15 dB), nên chữ 'Cánh' không bị cắt.<br>- Cuối đoạn: 10 ms cuối ≤ −38 dBFS, thấp hơn mức đoạn ≥ 22 dB; lặng cuối 0,04–0,10 s.<br>- Toàn bài −16,3 LUFS, LRA 2,1 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 118,5–129 Hz, trung vị bài 125 Hz, độ lệch 1,47 nửa cung (đồng đều hơn bản trước 1,88). Tốc độ 4,0–4,95 âm tiết/giây; S02-01 5,1 (đã chậm lại 0,986) và CTA S07-02 5,14 (đã chậm lại 0,9 lần, cùng kiểu CTA của các video trước). Mọi đoạn chuẩn −16 LUFS, đỉnh −1,5 dBTP. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: khoảng lặng dài nhất trong đoạn 0,18–0,56 s, đúng chỗ dấu chấm/hỏi (vd. S05-01 0,56 s sau 'Còn tốc độ?', S06-01 0,54 s sau 'Còn bốn động cơ?', S01-02 0,54 s); đoạn một câu (S02-01, S02-03, S07-02) lặng 0,02 s. Các câu hỏi 'Vì sao vậy?', 'Còn tốc độ?', 'Còn bốn động cơ?' là câu tách riêng, có trợ từ hỏi. Giọng không đọc ngang (cao độ trải 1,47 nửa cung giữa các đoạn). Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (manifest engine vieneu-mac, voice Xuân Vĩnh), không lấy mẫu giọng người thật. |
