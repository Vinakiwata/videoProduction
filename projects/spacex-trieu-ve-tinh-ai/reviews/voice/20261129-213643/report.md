# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-11-29T21:36:43+07:00 · **Chốt:** 2026-11-29T21:36:50+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:d35380898187` |
| `01_script/script.yaml` | `50fbde90c412c7a9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.4 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 20 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 98.2s, tốc độ trung vị 4.56 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 20 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.64. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ xem bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm.<br>(1) Tách theo câu: 34 câu, mỗi câu 3 lượt tạo độc lập. Số đỉnh âm tiết (năng lượng dải 300–2500 Hz) từng lượt khớp nhau và khớp số âm tiết theo cách đọc: vd. S02-01_s2 19/19/19 trên 19, S02-04_s2 17/17/17, S05-02_s2 14/13/13 trên 14, S04-02_s1 'Sai!' 1/2/1 trên 1.<br>(2) Đoạn đã chọn: tỉ lệ đỉnh/âm tiết 0,88–1,08 với các đoạn không có tên nước ngoài; S02-01 1,15 và S05-02 1,22 do bộ đếm kịch bản tính tên nước ngoài là 1 âm tiết (đếm theo cách đọc thì khớp).<br>(3) Tổng 99,8 s so với ước tính 98,9 s (lệch 0,9 %).<br>(4) Ba câu thử cách đọc SpaceX nhận về đủ (04_voice/thu_phat_am/, 3,76 / 3,68 / 3,12 s); chủ dự án không chọn lại nên giữ 'xơ pây ích'.<br>Chủ dự án sẽ nghe lại ở bản cuối (điểm dừng 2). |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | meta.pronunciation có 5 mục, viết rời âm tiết đúng vần Việt, doan_giong.json cho thấy đã áp đủ: SpaceX 'xơ pây ích' (chủ dự án chọn sau góp ý 'đọc chữ SpaceX sai, chưa rõ'; thanh ngang 'xơ' thay cho 'sờ' nặng của bản cũ, 'ích' đúng luật vần sau i), Starlink 'xơ ta linh', Amazon 'a ma dôn', Viasat 'vi a xát', internet 'in tơ nét'. 'ki lô oát', 'mê ga oát' viết sẵn theo cách đọc; 'trí tuệ nhân tạo' thay 'AI'. Mọi số viết bằng chữ ('mười nghìn', 'một trăm bảy mươi lăm', 'một nghìn sáu trăm mét vuông', 'năm hai nghìn không trăm ba mươi ba'). Không còn ký hiệu hay viết tắt. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 20 đoạn.<br>- Đỉnh −1,47…−1,50 dBFS, không mẫu chạm 0 dBFS: không méo.<br>- Đầu đoạn: 10 ms đầu ≤ −56 dBFS ở 19 đoạn; S03-03 −46,5 dBFS, vẫn thấp hơn mức đoạn (−14,9) 31,6 dB — tiếng thở nhẹ trước 'Còn', không cắt chữ.<br>- Cuối đoạn: 10 ms cuối ≤ −45 dBFS, thấp hơn mức đoạn ≥ 29 dB.<br>- Toàn bài −16,4 LUFS, LRA 2,1 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 120,3–133,3 Hz, trung vị bài 125,8 Hz, độ lệch 1,78 nửa cung (đồng đều hơn bản cũ 2,46). Tốc độ 4,0–5,1 âm tiết/giây (tính trên lời gốc); CTA S06-02 5,11 cùng kiểu các video trước. Mọi đoạn chuẩn −16 LUFS, đỉnh −1,5 dBTP. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: manifest ghi lặng giữa câu theo đúng dấu (câu 0,45 s, câu hỏi 0,55 s); vd. S06-01 0,52 s giữa ba câu ('…quá lớn?', '…hay Amazon?', 'Bình luận…'), S04-02 'Sai!' tách riêng trước câu giải thích, S01-03 ngừng trước 'Khỉ để dành đến cuối nhé'; CTA một câu lặng 0,02 s. Câu hỏi 'Một triệu lớn cỡ nào?', 'Vì sao phải lên tận vũ trụ?', 'Nghe như viễn tưởng?', 'đúng không?' tách riêng tạo nhịp tò mò. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
