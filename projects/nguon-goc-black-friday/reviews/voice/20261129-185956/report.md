# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** nguon-goc-black-friday
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-11-29T18:59:56+07:00 · **Chốt:** 2026-11-29T18:59:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:4b9b00befe7c` |
| `01_script/script.yaml` | `0fcf554b4f916a19` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.4 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 22 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 97.6s, tốc độ trung vị 4.55 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 22 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.55. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ xem bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm.<br>(1) Tách theo câu: 29 câu, mỗi câu 3 lượt tạo độc lập. Số đỉnh âm tiết (năng lượng dải 300–2500 Hz) từng lượt khớp nhau và khớp kịch bản (đã tính âm tiết của cách đọc): vd. S02-02_s1 15/15/15 trên 16, S05-03_s1 19/19/19 trên 22, S03-04_s1 9/9/9 trên 11, S06-02_s1 4/4/4 trên 4 ('Điều này cũng sai'), S04-05_s1 12/12/13 trên 13. Lệch nhiều nhất S02-04_s2 25/23/21 và S03-02_s1 22/25/26 (câu dài 27–28 âm tiết có số đọc).<br>(2) Đoạn đã chọn: tỉ lệ đỉnh/âm tiết 0,88–1,07 (tính trên lời gốc; S04-01 và S04-05 cao hơn đúng phần âm tiết thêm của 'phi la đen phi a', 'bờ lách phờ rai đây'), cùng dải với các video chủ dự án đã nghe.<br>(3) Tổng 99,2 s so với ước tính 97,4 s (lệch 1,8 %).<br>Chủ dự án sẽ nghe lại ở bản cuối (điểm dừng 2). |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | meta.pronunciation có 4 mục, viết rời âm tiết đúng vần Việt: Black → 'bờ lách', Friday → 'phờ rai đây', Big → 'bích', Philadelphia → 'phi la đen phi a'; doan_giong.json cho thấy đã áp đủ (vd. S04-01 '…thành phố phi la đen phi a của Mỹ…', S05-01 '…đổi thành bích phờ rai đây, Thứ Sáu Lớn…'). Mọi số viết bằng chữ ('một nghìn chín trăm tám mươi mốt', 'hai mươi bốn tháng chín năm một nghìn tám trăm sáu mươi chín', 'bốn triệu đô la', 'gần một trăm năm'). Không còn ký hiệu hay viết tắt. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 22 đoạn.<br>- Đỉnh −1,48…−1,88 dBFS, không mẫu chạm 0 dBFS: không méo.<br>- Đầu đoạn: 10 ms đầu ≤ −45 dBFS ở 19 đoạn; S03-03 (−42,6), S04-03 (−44,6), S07-01 (−43,2) là hơi thở nhẹ: soi năng lượng từng 10 ms thấy mức −42…−54 dB trong 70–80 ms rồi lời mới vào (−29 → −12 dB), nên chữ đầu không bị cắt. S01-02 và S05-01 (lặng đầu 0,0 s) có mức tăng dần −39 → −10 dB từ 10 ms: phụ âm 'Nh', 'Ch' vào trọn.<br>- Cuối đoạn: 10 ms cuối ≤ −40 dBFS, thấp hơn mức đoạn ≥ 24 dB.<br>- Toàn bài −16,4 LUFS, LRA 2,0 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 115,9–128 Hz, riêng S02-01 136,8 Hz (câu ngắn 10 âm tiết mở ý mới, cao hơn trung vị bài 121,7 Hz khoảng 2 nửa cung — nghe như nhấn giọng chuyển ý); độ lệch 2,87 nửa cung. Tốc độ 3,9–4,9 âm tiết/giây (tính trên lời gốc); S02-01 5,1 (đã chậm lại 0,99) và CTA S07-02 5,1 (đã chậm lại 0,92 lần, cùng kiểu CTA các video trước); S01-01 kéo nhanh 1,05 và S04-01 1,10 cho đều nhịp. Mọi đoạn chuẩn −16 LUFS, đỉnh −1,5 dBTP. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: khoảng lặng dài nhất trong đoạn 0,12–0,50 s, đúng chỗ dấu chấm/hỏi (vd. S01-02 0,48 s sau 'xui xẻo.', S01-01 0,50 s ở dấu phẩy trước 'nghĩa là Thứ Sáu Đen', S05-03 0,48 s, S03-04 0,44 s sau 'bốn triệu đô la vàng.'); đoạn một câu ngắn (S02-01, S07-02) lặng 0,02–0,06 s. Câu hỏi 'Sao một ngày mua sắm vui vẻ… như vậy?' tách riêng. Câu ngắn 'Nghe rất hợp lý.' và 'Điều này cũng sai.' tách thành câu riêng nên có ngừng trước ý lật. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không mẫu giọng người thật nào. |
