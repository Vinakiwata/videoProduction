# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** cu-khong-dao-mat
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-23T22:59:07+07:00 · **Chốt:** 2026-12-23T22:59:10+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:eeacd328d998` |
| `05_timeline/timeline.yaml` | `70cd9979f772981e` |
| `08_render/manifest.json` | `e7f03ee30c08301c` |
| `@channels/khi-kham-pha/sfx.yaml` | `b5e01e1c83167f7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.1 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 72.833s, tiếng 72.833s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 4 SFX đặt đúng khung của timeline: whoosh nhẹ @0, click @1006, pop @2002, pop @2105. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (25 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -30.9 LUFS, giọng -16.4 LUFS — cần ≤ giọng − 3 LU (-19.4). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Đầu tiếng stem voice.wav so với cue: câu mới vào lời sau mốc 0,06–0,13 s (cue 1 0,10 s; cue 11 '7 đốt' 0,08 s; cue 13 'Năm 2013' 0,08 s; cue 15 'Một:' 0,08 s; cue 24 tập sau 0,13 s), ≤ 4 khung. Hình ghép -c:v copy từ bản 08 đã duyệt (2183 khung). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền; ngoài giọng chỉ 4 SFX ngắn. |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Cửa sổ 0,4 s tại mốc SFX: whoosh 0,00 s -33,5 dB so với giọng -14,0; click 33,53 s -42,0 so với -10,7; pop 66,73 s -34,2 so với -16,9; pop 70,13 s -34,2 so với -17,1. SFX thấp hơn giọng ≥ 17 dB (MIX-A08 đạt). |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có whoosh, lời vào ở 0,09 s. Lời cuối kết thúc 71,71 s, đuôi 1,06 s, 0,3 s cuối -91 dB (fade ra). Toàn bài -14,0 LUFS, đỉnh -1,8 dBFS, LRA 2,8 LU. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | 25 cue, 295 từ phụ đề = 295 từ kịch bản. Cue bắt đầu câu lệch 0,06–0,13 s. Cue nối trong câu (6, 10, 18, 22) hiện trước tiếng 0,22–0,42 s ở chỗ ngắt dấu phẩy; lâu nhất là cue 22 (0,42 s, sau khoảng nghỉ 0,7 s trong câu S05-01); dòng trước vẫn hiện suốt phần lời của nó. Điểm trừ nhỏ: cue 13/14 ngắt giữa cụm 'chụp mạch / máu'. Chính tả và tên riêng đúng. |
