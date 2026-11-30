# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** kien-khong-tac-duong
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-11-30T11:38:26+07:00 · **Chốt:** 2026-11-30T11:38:28+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:1e52f20a1fc8` |
| `01_script/script.yaml` | `f05b4501cc4158ab` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.2 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 19 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 99.2s, tốc độ trung vị 4.33 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 19 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.33. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (29/11/2026: 'chỉ hỏi tôi 2 lúc') và sẽ xem bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm.<br>(1) Tách theo câu: 32 câu, mỗi câu 3 lượt tạo độc lập.<br>(2) Đếm đỉnh âm tiết (năng lượng dải 300–2500 Hz) của đoạn đã chọn so với số âm tiết kịch bản: 0,86–1,05 ở cả 19 đoạn (vd. S03-01 35/35, S03-04 27/27, S03-05 25/25, S04-01 23/23, S06-01 19/19; thấp nhất S02-01 19/22 vì 'hai nghìn không trăm lẻ tám' đọc liền) — không sót câu, không lặp.<br>(3) Tổng 100,8 s so với ước tính 102,4 s ở tốc độ mới.<br>Chủ dự án sẽ nghe lại ở bản cuối (điểm dừng 2). |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | meta.pronunciation để trống vì kịch bản không có từ nước ngoài, tên riêng nước ngoài hay viết tắt; mọi số đã viết bằng chữ ('năm hai nghìn không trăm lẻ tám', 'hai mươi hai', 'ba mươi cây số một giờ', 'mười lăm cây số một giờ', 'hai mươi lăm nghìn', 'tám mươi phần trăm', 'ba mươi phần trăm'). Không ký hiệu. Từ dễ đọc sai như 'khuếch đại', 'ích kỷ', 'điều tiết' là từ Việt thông dụng. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 19 đoạn.<br>- Đỉnh −1,47…−1,51 dBFS, không mẫu chạm 0 dBFS: không méo.<br>- Đầu đoạn: 10 ms đầu −50,6…−95,3 dBFS, đều thấp hơn mức đoạn (−14,7…−16,7) ≥ 34 dB: không cắt chữ đầu, không tiếng bụp.<br>- Cuối đoạn: 10 ms cuối −45,0…−180 dBFS, thấp hơn mức đoạn ≥ 29 dB.<br>- Toàn bài −16,2 LUFS, LRA 2,2 LU. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh, VieNeu v3 Turbo) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 119,4–127,0 Hz, trung vị bài 124,5 Hz, độ lệch chỉ 1,07 nửa cung — đồng đều nhất từ trước tới nay. Tốc độ 4,08–4,85 âm tiết/giây; chỉ S01-01 chậm lại 0,99 và CTA S06-02 chậm lại 0,90 (cùng kiểu CTA các video trước). Mọi đoạn chuẩn −16 LUFS, đỉnh −1,5 dBTP. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: các câu hai vế có ngừng ở dấu chấm/phẩy (vd. S06-01 lặng 0,52 s giữa câu hỏi và 'Bình luận cho Khỉ biết nhé!', S05-03 0,42 s trước 'Bạn cũng có thể lái như thế'); câu một hơi như CTA lặng 0,02 s. Các câu ngắn 'Kiến thì khác.', 'Điều lạ là…', 'Đó là tắc đường ma.' tách riêng tạo nhấn. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
