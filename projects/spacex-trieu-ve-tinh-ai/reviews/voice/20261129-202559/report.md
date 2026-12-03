# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-11-29T20:25:59+07:00 · **Chốt:** 2026-11-29T20:26:01+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:24e6e188a60e` |
| `01_script/script.yaml` | `fbe4d1eb19a56215` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.1 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 18 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 91.6s, tốc độ trung vị 4.55 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 18 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.6. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ xem bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm.<br>(1) Tách theo câu: 28 câu, mỗi câu 3 lượt tạo độc lập. Số đỉnh âm tiết (năng lượng dải 300–2500 Hz) từng lượt khớp nhau và khớp kịch bản (đã tính âm tiết của cách đọc): vd. S03-03_s1 26/25/25 trên 28, S04-01_s2 9/9/9 trên 9, S06-01_s1 11/11/11 trên 12, S06-01_s2 9/9/9 trên 10, S02-01_s1 5/5/5 trên 5. Lệch nhiều nhất S05-02_s1 16/11/13 trên 16 (dây chuyền chọn theo tốc độ và cao độ; đoạn S05-02 đã chọn đạt 26 trên 28).<br>(2) Đoạn đã chọn: tỉ lệ đỉnh/âm tiết 0,88–1,08, cùng dải với các video chủ dự án đã nghe.<br>(3) Tổng 93,2 s so với ước tính 93,6 s (lệch 0,4 %).<br>Chủ dự án sẽ nghe lại ở bản cuối (điểm dừng 2). |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | meta.pronunciation có 6 mục, viết rời âm tiết đúng vần Việt: SpaceX 'sờ pây ếch', Starmind 'sờ ta mai', Amazon 'a ma dôn', Viasat 'vi a xát', internet 'in tơ nét', chip 'chíp'; doan_giong.json cho thấy đã áp đủ. 'la de', 'mê ga oát', 'ki lô oát' viết sẵn theo cách đọc; 'trí tuệ nhân tạo' thay 'AI'. Mọi số viết bằng chữ ('mười bảy nghìn', 'một trăm bảy mươi lăm', 'một nghìn sáu trăm mét vuông', 'năm hai nghìn không trăm ba mươi ba'). Không còn ký hiệu hay viết tắt. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 18 đoạn.<br>- Đỉnh −1,49…−1,51 dBFS, không mẫu chạm 0 dBFS: không méo.<br>- Đầu đoạn: 10 ms đầu ≤ −49 dBFS ở 16 đoạn; S02-02 (−42,7) và S03-01 (−43,0) là hơi thở nhẹ: soi năng lượng từng 10 ms thấy mức −43…−55 dB trong 70–80 ms rồi lời mới vào (−30 dB trở lên), nên chữ đầu không bị cắt.<br>- Cuối đoạn: 10 ms cuối ≤ −45 dBFS, thấp hơn mức đoạn ≥ 29 dB.<br>- Toàn bài −16,1 LUFS, LRA 2,3 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 114,7–132,2 Hz, trung vị bài 124,8 Hz, độ lệch 2,46 nửa cung. Tốc độ 4,05–4,85 âm tiết/giây (tính trên lời gốc); S02-02 và S03-04 5,1 (đã chậm lại 0,97 và 0,99) và CTA S06-02 5,1 (đã chậm lại 0,92 lần, cùng kiểu CTA các video trước). Mọi đoạn chuẩn −16 LUFS, đỉnh −1,5 dBTP. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: khoảng lặng dài nhất trong đoạn 0,18–0,62 s, đúng chỗ dấu chấm/hỏi (vd. S04-02 0,62 s sau 'mang nhiệt đi.', S03-04 0,56 s ở dấu phẩy trước 'và nói chuyện…', S01-01 0,52 s, S06-01 0,52 s giữa các câu hỏi); CTA một câu lặng 0,04 s. Các câu hỏi 'đúng không?', 'Một triệu nhiều cỡ nào?', 'sẽ thành công không?' tách riêng; câu ngắn 'Nhưng có một cái bẫy.', 'Rồi còn chuyện va chạm.', 'Giấy phép cũng có hạn.' tạo ngừng trước ý lật. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
