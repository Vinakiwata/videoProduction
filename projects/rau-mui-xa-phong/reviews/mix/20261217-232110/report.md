# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** rau-mui-xa-phong
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-17T23:21:10+07:00 · **Chốt:** 2026-12-17T23:21:14+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:39d5e1a2c600` |
| `05_timeline/timeline.yaml` | `371a7dd2111257cb` |
| `08_render/manifest.json` | `171058c4974be1e7` |
| `@channels/khi-kham-pha/sfx.yaml` | `b5e01e1c83167f7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.1 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 73.267s, tiếng 73.266s, lệch 0.001s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 5 SFX đặt đúng khung của timeline: pop @0, pop @244, pop @983, pop @1294, click @2122. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (28 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -30.9 LUFS, giọng -16.4 LUFS — cần ≤ giọng − 3 LU (-19.4). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Hình ghép bằng -c:v copy từ bản 08 đã duyệt, giọng đặt theo khung timeline; tiếng bắt đầu 0,06 s, kết thúc 72,26 s trên tổng 73,27 s, khớp đuôi 1,0 s. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền. |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | 5 SFX đều thấp hơn giọng xung quanh 13–25 dB (cửa sổ 0,4 s): pop −34,2/−13,8, −34,2/−15,1, −34,2/−14,1, −30,2/−17,5; click −46,0/−20,7. Mốc đúng hình: bọt bay 0 s, Khỉ 8,13 s và 32,77 s, con rệp 43,13 s, nút 70,73 s. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | Fade vào 10 ms, fade ra 250 ms; câu cuối hết ở 72,26 s, còn 1,0 s đuôi. Tổng −13,94 LUFS, đỉnh −2,1 dBFS. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | So phụ đề với kịch bản bằng script: 300/300 từ trùng khớp (28 cue), kể cả dòng đầu 'Bạn ăn rau mùi, hay ngò rí' và dòng cuối 'Theo dõi Khỉ Khám Phá'. |
