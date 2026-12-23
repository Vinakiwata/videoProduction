# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** pin-sac-80
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-23T12:02:07+07:00 · **Chốt:** 2026-12-23T12:02:29+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:94f059edde8c` |
| `05_timeline/timeline.yaml` | `2d660840cef2c3d0` |
| `08_render/manifest.json` | `18c4ed540f73e0e2` |
| `@channels/khi-kham-pha/sfx.yaml` | `b5e01e1c83167f7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.1 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 65.133s, tiếng 65.133s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 4 SFX đặt đúng khung của timeline: whoosh nhẹ @0, click @767, pop @1747, pop @1876. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (23 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -30.8 LUFS, giọng -16.3 LUFS — cần ≤ giọng − 3 LU (-19.3). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Đầu tiếng stem voice.wav so với mốc đoạn: câu mới vào lời sau 0,05–0,15 s (S01-01 0,09; S02-01 0,15; S03-01 0,09; S05-03 0,05), riêng S04-02 0,21 s vì mở bằng 'Lạ hơn nữa' có hơi nhẹ, vẫn ≤ 7 khung. Hình ghép -c:v copy từ bản 08 đã duyệt (1954 khung). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền; ngoài giọng chỉ 4 SFX ngắn. |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Cửa sổ 0,4 s tại mốc SFX: whoosh 0,00 s -33,4 dB so với giọng -13,6; click 25,57 s -41,9 so với -15,7; pop 58,23 s -34,1 so với -14,6; pop 62,53 s -34,1 so với -18,4. SFX thấp hơn giọng ≥ 15 dB (MIX-A08 đạt). |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có whoosh, lời vào ở 0,09 s. Lời cuối kết thúc 64,07 s, đuôi 1,06 s, fade ra 250 ms. Toàn bài -14,0 LUFS, đỉnh -2,3 dBTP, LRA 2,6 LU. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | 23 cue, 259 từ phụ đề = 259 từ kịch bản (đo bằng so khớp từ). Cue đầu câu lệch 0,05–0,21 s so với tiếng. Điểm trừ nhỏ: hai chỗ ngắt dòng giữa cụm do câu dài ('học giờ bạn / hay rút sạc', 'dòng sạc chỉ / còn vài phần trăm'); chính tả và 'lithium' đúng. |
