# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** lo-cua-so-may-bay
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-03T21:35:16+07:00 · **Chốt:** 2026-12-03T21:35:22+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:83582446ffb6` |
| `05_timeline/timeline.yaml` | `f2368583fdb05a3b` |
| `08_render/manifest.json` | `0ac19f6ed4d04fa2` |
| `@channels/khi-kham-pha/sfx.yaml` | `1d9b587406926545` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.3 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 121.000s, tiếng 121.000s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 6 SFX đặt đúng khung của timeline: whoosh nhẹ @0, whoosh nhẹ @30, pop @938, pop @2455, pop @3436, click @3537. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (42 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -27.1 LUFS, giọng -16.6 LUFS — cần ≤ giọng − 3 LU (-19.6). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 1,01 s (đoạn S01-01 bắt đầu khung 30) và lời cuối ở 119,97 s, đuôi im tới 121,0 s. Video -c:v copy dài bằng tiếng (MIX-A03: 121,0 s, 3630 khung). 6 SFX đặt đúng khung (MIX-A05): 0,00 / 1,00 / 31,27 / 81,83 / 114,53 / 117,90 s, trùng cue hình đã kiểm ở cổng timeline và trình chiếu. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Không âm nền khác: stem SFX chỉ có 6 tiếng ngắn. Đuôi 1 giây cuối: giọng im, SFX im. Bản mix −14,0 LUFS, LRA 2,6 LU, đỉnh −1,3 dBFS (MIX-A02 đạt); SFX to nhất thấp hơn giọng (MIX-A08 đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −29,7 (ảnh bìa, chưa có lời); whoosh 1,00 −33,7/−14,7 (câu móc); pop 31,27 −34,4/−17,7 (Khỉ ngạc nhiên); pop 81,83 −30,4/−14,5 (tấm khiên bật vào); pop 114,53 −34,4/−16,6 (Khỉ vui); click 117,90 −46,2/−22,9 (nút THEO DÕI). Khi trùng lời, SFX thấp hơn giọng 16–23 dB; không tiếng nào đè từ khoá. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (−29,7 dB trong 0,4 s đầu), fade vào 10 ms, lời vào lúc 1,01 s; file giọng có lặng đầu ≥ 39,6 dB dưới mức đoạn nên không cắt âm tiết 'Lần'. 2 giây cuối: CTA kết thúc ở 119,97 s; đuôi 1,03 s cuối im, fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 42 cue phụ đề được 488 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (488 từ). Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật. Đọc lại cả 74 dòng: đã thêm 3 cụm không ngắt (quan trọng, ngọn núi, ba lớp) kèm test; không dòng nào ngắt giữa từ ghép. |
