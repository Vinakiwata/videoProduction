# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** meo-keu-meo-voi-nguoi-reels
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-29T16:00:14+07:00 · **Chốt:** 2026-12-29T16:00:17+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:17a3537bf280` |
| `05_timeline/timeline.yaml` | `5af10769f80ee6e5` |
| `08_render/manifest.json` | `f224930c3f491a78` |
| `@channels/khi-kham-pha/sfx.yaml` | `b5e01e1c83167f7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.2 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 74.000s, tiếng 74.000s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 3 SFX đặt đúng khung của timeline: pop @0, pop @1983, pop @2141. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (26 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -34.9 LUFS, giọng -16.4 LUFS — cần ≤ giọng − 3 LU (-19.4). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Đầu tiếng các đoạn vào lời sau 0,02–0,06 s so với mốc (đo ở bước voice), ≤ 2 khung; lời đầu ở 0,02 s. Hình ghép -c:v copy từ bản 08 đã duyệt (2220 khung h264). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền; ngoài giọng chỉ 3 SFX pop ngắn. |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Cửa sổ 0,4 s tại mốc SFX (đo trên stems): pop 0,00 s −34,2 dB so với giọng −19,7; pop 66,1 s −34,2 so với −15,2; pop 71,37 s −34,3 so với −17,2. SFX thấp hơn giọng ≥ 14 dB, MIX-A08 đạt. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có pop, lời vào ở 0,02 s. Lời cuối kết thúc khoảng 73,0 s, đuôi 1,0 s tới 74,0 s, fade ra 250 ms. Toàn bài −14,0 LUFS, đỉnh −2,2 dBFS, LRA 2,5 LU. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | 26 cue, 301 từ phụ đề = 301 từ kịch bản. Ngắt dòng theo cụm (vd. 'Hai con mèo lớn gặp nhau \| gần như không bao giờ kêu meo với nhau.', 'Lạ hơn nữa: khi đói, nhiều con mèo giấu \| một tiếng khóc vào trong tiếng gừ gừ.', 'Muốn đáp lời mèo? \| Hãy nhìn nó, nheo mắt rồi chớp thật chậm.'). |
