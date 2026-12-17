# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** sao-bien
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-17T21:09:31+07:00 · **Chốt:** 2026-12-17T21:09:35+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:ce63f88670c3` |
| `05_timeline/timeline.yaml` | `b07ee30840d565d7` |
| `08_render/manifest.json` | `a22c57f2b218f6ed` |
| `@channels/khi-kham-pha/sfx.yaml` | `b5e01e1c83167f7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.2 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 72.433s, tiếng 72.433s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 8 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @223, pop @675, bubble @1024, pop @1037, pop @1438, pop @1599, click @2096. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (25 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -30.5 LUFS, giọng -16.4 LUFS — cần ≤ giọng − 3 LU (-19.4). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Hình ghép bằng -c:v copy từ bản 08 đã duyệt, giọng đặt theo khung timeline; tiếng bắt đầu 0,05 s, kết thúc 71,42 s trên tổng 72,43 s, khớp đuôi 1,0 s. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền. |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | 8 SFX đều thấp hơn giọng xung quanh 11–25 dB (cửa sổ 0,4 s): whoosh −33,5/−14,0; pop −30,2 đến −34,2; bubble −31,5/−15,3; click −46,0/−20,7; câu nối mới (hải sâm) nằm ở 65,9–68,8 s. Mốc đúng hình: khe hé 22,50 s, tiêu hoá 34,13 s, mười con 47,93 s. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | Fade vào 10 ms, fade ra 250 ms; câu cuối hết ở 71,42 s, còn 1,0 s đuôi. Tổng −14,0 LUFS, đỉnh −2,2 dBFS. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | So phụ đề với kịch bản: 290/290 từ trùng khớp (25 cue), kể cả dòng đầu 'Con sao biển này đang ăn' và dòng cuối 'Theo dõi Khỉ Khám Phá'. |
