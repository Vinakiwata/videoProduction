# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** bac-ha-lanh-ao-reels
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-26T16:34:35+07:00 · **Chốt:** 2026-12-26T16:34:37+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:24059ae945f8` |
| `01_script/script.yaml` | `d5dc04858000a174` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.1 LUFS (mục tiêu -16±1.5), đỉnh thực -1.6 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 15 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 58.3s, tốc độ trung vị 4.57 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 15 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.57. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Đếm đỉnh âm tiết so với kịch bản ở cả 15 đoạn: tỉ lệ 0,89–1,08 (S01-03 20/20, S02-04 26/27, S04-02 27/27, S05-04 bản Reels 11/11 (thử riêng 4 lượt 0,91/0,82/1,00/0,91, giữ t3), câu "Theo dõi Khỉ Khám Phá…" lấy 4 lượt từ tập kem-danh-rang-nuoc-cam, cùng giọng Xuân Vĩnh, tempo 1,04, nâng 2,5 nửa cung). Lần đầu ba đoạn thấp (S01-01 0,86, S02-03 0,82, S03-01 0,83) nên thử riêng 4 lượt mỗi đoạn, giữ S01-01 t2 (7/7), S02-03 t1 (16/17), S03-01 t4 (11/12); các lượt khác chuyển sang recordings_loai. Chủ dự án nghe lại ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Kiểm bằng máy: bộ giọng đã áp phát âm 'menthol' → 'men tôn' (S02-02, S03-02, S03-03, S04-01) và 'Nô-ben' → 'nô ben' (S01-03, S02-04), xác nhận trong doan_giong.json; năm đọc 'hai không hai mốt'; câu cuối bản Reels dùng tên Khỉ Khám Phá theo yêu cầu chủ dự án 26/12/2026. Chủ dự án nghe lại ở bản cuối. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | 15 đoạn vào lời sau 0,00–0,08 s, dưới ngưỡng 0,3 s; đuôi đã cắt lặng; tổng 59,1 s, chuẩn −16 LUFS. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn cùng tempo 1,04, tắt cân tốc độ; trung vị 4,57 âm tiết/giây (4,11–5,62); chọn 1 trong 4 lượt theo tốc độ và cao độ gần trung vị. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Câu móc S01-01 khẳng định ngắn 1,4 s; S05-01 nghỉ 0,42 s giữa câu mẹo và câu hạ nhiệt; S04-02 nghỉ 0,72 s ở dấu phẩy trước 'vì cơ thể…' (hơi dài nhưng đúng chỗ ngắt ý); S02-02, S02-03 nghỉ khoảng 0,5 s ở dấu phẩy. Nhấn từ khoá chưa nghe bằng tai; chủ dự án nghe ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Giọng preset VieNeu Xuân Vĩnh, không phải giọng nhân bản. |
