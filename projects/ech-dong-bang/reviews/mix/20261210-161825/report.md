# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** ech-dong-bang
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-10T16:18:25+07:00 · **Chốt:** 2026-12-10T16:18:31+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:decbb8a7a4f3` |
| `05_timeline/timeline.yaml` | `a36b10d6006238ba` |
| `08_render/manifest.json` | `acfff748e68c565e` |
| `@channels/khi-kham-pha/sfx.yaml` | `88fb6e825ec8a9fe` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.4 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 107.200s, tiếng 107.200s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 5 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @610, pop @1219, pop @2912, click @3138. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (43 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -31.5 LUFS, giọng -17.0 LUFS — cần ≤ giọng − 3 LU (-20.0). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 0,02 s (lời vào ngay, không bìa tĩnh) và lời cuối ở 106,10 s, đuôi im tới 107,20 s. Video -c:v copy dài bằng tiếng (lint SẠCH). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Stem SFX chỉ có 5 tiếng ngắn. Bản mix −14,01 LUFS; đỉnh thật trong giới hạn −1,5 dBTP (lint đạt, không méo). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −34,1/−15,3 (mở cùng câu móc); pop 20,33 −34,8/−15,6 (Khỉ thắc mắc, câu hỏi 1); pop 40,63 −34,8/−15,9 (Khỉ ngạc nhiên, câu hỏi 2); pop 97,07 −34,8/−14,9 (Khỉ vui); click 104,60 −46,6/−24,6 (nút THEO DÕI). Mọi SFX thấp hơn giọng ≥ 18 dB, không che từ khoá. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: lời bắt đầu ở 0,02 s cùng whoosh nhẹ, fade vào 10 ms không cắt âm tiết 'Có'. 2 giây cuối: lời kêu gọi kết thúc ở 106,10 s; đuôi ~1 s im, fade ra 250 ms êm. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 43 cue phụ đề được 443 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (443 từ). Đọc lại cue 1 ('Có loài ếch đóng băng cả mùa đông / rồi sống lại.'), cue 5 và 28 (âm … độ C không tách), cue 40 ('bảy tháng'), cue câu hỏi và cue cuối: ngắt sau dấu câu, không tách từ ghép. |
