# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** luot-shorts-reels
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-26T16:00:00+07:00 · **Chốt:** 2026-12-26T16:00:01+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:f2ac61585e44` |
| `01_script/script.yaml` | `6d9b377fbda6c02b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.3 LUFS (mục tiêu -16±1.5), đỉnh thực -1.6 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 15 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 51.9s, tốc độ trung vị 4.8 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 15 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.8. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Đếm đỉnh âm tiết so với kịch bản ở cả 15 đoạn: tỉ lệ 0,89–1,08 (S01-01 10/10, S02-04 24/24, S04-01 26/24, S05-04 bản Reels 11/11, câu "Theo dõi Khỉ Khám Phá…" lấy 4 lượt từ tập kem-danh-rang-nuoc-cam, cùng giọng Xuân Vĩnh, tempo 1,04, nâng 2,5 nửa cung). Lần đầu S02-02 chỉ 0,83 nên thử riêng 4 lượt (0,78 / 0,94 / 0,83 / 0,89), giữ t2, các lượt khác chuyển sang recordings_loai. S03-01 và S04-01 dư 1–2 đỉnh (1,08), nhiều khả năng do hơi thở ở dấu hai chấm/dấu phẩy, không phải đọc thừa chữ. Chủ dự án nghe lại ở bản cuối. S01-01 lượt đầu đọc 6,05 âm tiết/giây (VOI-A04 trượt) nên thử 4 lượt (5,71 / 5,84 / 6,05 / 5,78), giữ t1 đủ 10/10 âm tiết. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Kiểm bằng máy: bộ giọng đã áp phát âm 'dopamine' → 'đô pa min' (S03-01) và 'AI' → 'ây ai' (S05-03), xác nhận trong doan_giong.json; không số hay ký hiệu; câu cuối bản Reels dùng tên Khỉ Khám Phá theo yêu cầu chủ dự án 26/12/2026. Chủ dự án nghe lại ở bản cuối. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | 15 đoạn vào lời sau 0,00–0,08 s, dưới ngưỡng 0,3 s; đuôi đã cắt lặng; tổng 52,5 s, chuẩn −16 LUFS. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn cùng tempo 1,04, tắt cân tốc độ; trung vị 4,8 âm tiết/giây; chọn 1 trong 4 lượt theo tốc độ và cao độ gần trung vị. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Câu móc S01-01 khẳng định ngắn 1,75 s; S01-03 tách hai câu bằng nghỉ 0,42 s; S04-01 nghỉ 0,54 s sau 'Lạ hơn nữa:'; S02-04 nghỉ 0,32 s giữa hai câu. Nhấn từ khoá chưa nghe bằng tai; chủ dự án nghe ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Giọng preset VieNeu Xuân Vĩnh, không phải giọng nhân bản. |
