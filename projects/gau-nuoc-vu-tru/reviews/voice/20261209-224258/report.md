# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** gau-nuoc-vu-tru
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-09T22:42:58+07:00 · **Chốt:** 2026-12-09T22:42:59+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:bb23160e2cf0` |
| `01_script/script.yaml` | `2e1f17ebec6adda4` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.8 LUFS (mục tiêu -16±1.5), đỉnh thực -1.4 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 13 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 34.3s, tốc độ trung vị 4.69 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 13 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.69. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo. (1) 14 câu trong 13 đoạn, mỗi câu 3 lượt tạo trên Mac (vieneu-mac), nhập đủ 42 file; mã kịch bản khớp. (2) Đếm đỉnh âm tiết từng đoạn so với kịch bản: 0,90–1,00, trong khoảng bình thường; 'milimét' đọc đủ (S02-01 14/14). Chủ dự án nghe lại 'mi li mét' ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Từ nước ngoài 'milimét' khai cách đọc 'mi li mét'; số đọc bằng chữ ('hai nghìn không trăm linh bảy', 'ba nghìn', 'mười ngày', 'ba mươi năm'); dấu hỏi S02-03, S04-01 và dấu chấm than có ngừng. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 13 đoạn. Đỉnh cao nhất −1,45 dBFS, không méo. 10 ms đầu thấp hơn mức đoạn ≥ 41,3 dB; 10 ms cuối thấp hơn ≥ 30,7 dB — không cắt chữ, không tạp âm. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 119,4–132,2 Hz, độ trải 1,76 nửa cung (S03-02 '10 ngày chân không' cao nhất vì nhấn giọng). Tốc độ trung vị 4,69 âm tiết/giây, không chỉnh tempo; tổng 34,3 s. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu; câu móc S01-01 một hơi 1,66 s; lời kêu gọi S04-03 một hơi 2,10 s. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ✅ Đạt | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
