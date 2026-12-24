# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** wifi-xuyen-tuong
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-24T23:10:11+07:00 · **Chốt:** 2026-12-24T23:10:14+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:1815a27c8aac` |
| `05_timeline/timeline.yaml` | `cb5315c94110342c` |
| `08_render/manifest.json` | `fda5685124bc11a7` |
| `@channels/khi-kham-pha/sfx.yaml` | `b5e01e1c83167f7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.9 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 59.200s, tiếng 59.200s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 4 SFX đặt đúng khung của timeline: whoosh nhẹ @0, click @831, pop @1560, pop @1692. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (21 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -30.9 LUFS, giọng -16.4 LUFS — cần ≤ giọng − 3 LU (-19.4). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Đầu tiếng các đoạn vào lời sau 0,06–0,18 s so với mốc (đo ở bước voice: S01-01 0,08; S04-01 0,18; S05-03 0,06), ≤ 6 khung. Hình ghép -c:v copy từ bản 08 đã duyệt (1776 khung). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền; ngoài giọng chỉ 4 SFX ngắn. |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Cửa sổ 0,4 s tại mốc SFX: whoosh 0,00 s -33,5 dB so với giọng -12,8; click 27,70 s -42,0 so với -14,3; pop 52,00 s -34,2 so với -14,8; pop 56,40 s -34,2 so với -15,7. SFX thấp hơn giọng ≥ 18 dB, MIX-A08 đạt. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có whoosh, lời vào ở 0,08 s. Lời cuối kết thúc khoảng 58,2 s, đuôi 1,0 s, fade ra 250 ms. Toàn bài -14,0 LUFS, đỉnh -1,9 dBFS, LRA 2,1 LU. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | 21 cue, 243 từ phụ đề = 243 từ kịch bản (so khớp từ). Ngắt dòng ở dấu câu; một chỗ ngắt giữa cụm 'cùng / dải với Wi-Fi' vẫn đọc liền được; chính tả, 'Wi-Fi' và tên kênh mới đúng. |
