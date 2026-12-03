# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** mat-troi-cua-qua-khu
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-01T11:12:56+07:00 · **Chốt:** 2026-12-01T11:13:01+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:c4ba163283a6` |
| `05_timeline/timeline.yaml` | `b0559f711c7916df` |
| `08_render/manifest.json` | `1f72e2557d5a0177` |
| `@channels/khi-kham-pha/sfx.yaml` | `1d9b587406926545` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.3 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 119.200s, tiếng 119.200s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 16 SFX đặt đúng khung của timeline: whoosh nhẹ @0, whoosh nhẹ @30, pop @135, whoosh nhẹ @311, pop @583, click @1007, whoosh nhẹ @1125, pop @1684, pop @1932, pop @2021, click @2443, pop @2676, whoosh nhẹ @2744, pop @3158, pop @3396, click @3485. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (43 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -27.2 LUFS, giọng -16.7 LUFS — cần ≤ giọng − 3 LU (-19.7). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 1,07 s (đoạn S01-01 bắt đầu khung 30 = 1,00 s + lặng đầu của file) và lời cuối ở 118,13 s, đuôi im tới 119,20 s. Video -c:v copy dài bằng tiếng (MIX-A03: 119,2 s, 3576 khung). 16 SFX đặt đúng khung (MIX-A05): 0,00 / 1,00 / 4,50 / 10,37 / 19,43 / 33,57 / 37,50 / 56,13 / 64,40 / 67,37 / 81,43 / 89,20 / 91,47 / 105,27 / 113,20 / 116,17 s, trùng cue hình đã kiểm ở cổng timeline và trình chiếu. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Không có âm nền khác: stem SFX chỉ có 16 tiếng ngắn. Đuôi 1 giây cuối −180 dBFS ở cả hai stem (im hẳn). Bản mix −14,0 LUFS, LRA 3,6 LU, đỉnh thực −1,3 dBFS (MIX-A02 đạt, ≤ −1 dBTP); SFX to nhất thấp hơn giọng (MIX-A08 đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng cùng cửa sổ, dBFS): whoosh 0,00 −29,8 (ảnh bìa, chưa có lời); whoosh 1,00 −33,8/−20,3 (chữ đầu); pop 4,50 −34,5/−13,4 (đồng hồ); whoosh 10,37 −33,8/−18,9 (vào vũ trụ); pop 19,43 −34,5/−14,8 ('= 8 phút 20 giây'); click 33,57 −42,3/−12,5 (sơ đồ 2017); whoosh 37,50 −33,8/−16,2 (vào mặt cắt); pop 56,13 −34,5/−14,4 ('170.000 năm'); pop 64,40 −34,5/−17,2 (dấu hỏi); pop 67,37 −34,5/−14,5 (hạt ma); click 81,43 −42,3/−41,2 (núi, rơi vào chỗ ngừng); pop 89,20 −34,5/−13,8 (Khỉ thích lắm); whoosh 91,47 −33,8/−17,7 (hoàng hôn); pop 105,27 −34,5/−20,0 (mắt gạch chéo); pop 113,20 −30,5/−20,5 (Khỉ vui); click 116,17 −46,3/−20,6 (nút THEO DÕI). Khi trùng lời, SFX thấp hơn giọng 13–30 dB; không tiếng nào đè từ khoá. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (−29,8 dB trong 0,4 s đầu), fade vào 10 ms, lời vào lúc 1,07 s; file giọng có lặng đầu ≥ 38 dB nên không cắt âm tiết 'Bạn'. 2 giây cuối: CTA kết thúc ở 118,13 s; đuôi 1 s cuối −180 dB, fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép các cue phụ đề 09 được 473 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (473 từ) — phụ đề hiện 'neutrino' (chữ viết), giọng đọc 'nơ tri nô'. Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (0,40–0,58 s); đầu câu theo start_frame. Đọc lại cả 43 cụm: lần đầu thấy 4 chỗ ngắt xấu ('lõi Mặt / Trời', 'năng / lượng', 'đúng / bằng', 'y / như') → thêm luật NO_BREAK có test (test_split_lines_sun_past_phrases), dựng lại timeline và mix; nay không cụm nào ngắt giữa 'Mặt Trời', 'năng lượng', 'ki lô mét', 'mi li mét', 'chân trời'. |
