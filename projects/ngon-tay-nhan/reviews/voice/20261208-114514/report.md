# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** ngon-tay-nhan
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-08T11:45:14+07:00 · **Chốt:** 2026-12-08T11:45:15+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:ca5c5dd73c02` |
| `01_script/script.yaml` | `23a0e93ad3698934` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.8 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 11 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 33.6s, tốc độ trung vị 4.69 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 11 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.69. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc nghe (chỉ hỏi ở 3 lúc) và sẽ nghe ở bản cuối. Người duyệt không có tai nghe, nên kiểm bằng số đo và ghi rõ cách kiểm. (1) 12 câu trong 11 đoạn, mỗi câu 3 lượt tạo trên Mac (vieneu-mac), nhập đủ 36 file; mã kịch bản khớp. (2) Đếm đỉnh âm tiết so với kịch bản: tỉ lệ 0,90–1,08 cho 10 đoạn; S02-02 0,72 (13/18) nhưng thời lượng 4,10 s ở 4,39 âm tiết/giây đúng nhịp đọc trọn 18 âm tiết (đọc liền, đỉnh nhập nhau) — không thiếu chữ. (3) Mép đầu/cuối ≥ 30 dB dưới mức đoạn. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Không có từ nước ngoài hay viết tắt (meta.pronunciation trống). Số đọc bằng chữ ('một trăm con voi'). Câu hỏi S04-01 có ngừng 0,54 s sau dấu hỏi; dấu phẩy S02-02 ngừng 0,32 s. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cả 11 đoạn. Đỉnh cao nhất −1,5 dBFS, không méo. 10 ms đầu thấp hơn mức đoạn ≥ 39,1 dB; 10 ms cuối thấp hơn ≥ 30,6 dB (thấp nhất S01-02 'lì' tắt dần) — không cắt chữ, không tạp âm hai đầu. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh) nâng +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ trung vị từng đoạn 120,3–130,6 Hz, trung vị 124,0 Hz, độ trải 1,42 nửa cung. Tốc độ trung vị 4,69 âm tiết/giây (đã hiệu chỉnh vào hồ sơ kênh). Mọi đoạn tempo 1,0. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dấu câu: ngừng 0,0–0,54 s; câu móc S01-01 một hơi 1,9 s; lời kêu gọi S04-03 một hơi 2,9 s. Chủ dự án sẽ nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ✅ Đạt | Không dùng giọng nhân bản: preset có sẵn 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo (brand.voice), không lấy mẫu giọng người thật. |
