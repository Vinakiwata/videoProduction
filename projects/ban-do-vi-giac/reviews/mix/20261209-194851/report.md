# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** ban-do-vi-giac
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-09T19:48:51+07:00 · **Chốt:** 2026-12-09T19:48:54+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:998a623da88e` |
| `05_timeline/timeline.yaml` | `4b1d442c9b621db8` |
| `08_render/manifest.json` | `9db93075523e607e` |
| `@channels/khi-kham-pha/sfx.yaml` | `88fb6e825ec8a9fe` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.2 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 41.633s, tiếng 41.633s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 5 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @98, pop @443, pop @1003, click @1156. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (17 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -31.7 LUFS, giọng -17.2 LUFS — cần ≤ giọng − 3 LU (-20.2). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 0,07 s (lời vào ngay đầu, không bìa tĩnh) và lời cuối ở 40,55 s, đuôi im tới 41,63 s. Video -c:v copy dài bằng tiếng (lint SẠCH). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Stem SFX chỉ có 5 tiếng ngắn. Bản mix −13,9 LUFS, LRA 3,2 LU; ebur128 đo đỉnh thật −1,2 dBFS (MIX-A lint đạt; thấp hơn 0 dBFS, không méo). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −34,3/−17,1 (mở cùng câu móc); pop 3,27 −35,0/−18,9 (Khỉ ngạc nhiên); pop 14,77 −35,0/−17,3 (Khỉ thắc mắc, móc giữa bài); pop 33,43 −35,0/−15,8 (Khỉ vui); click 38,53 −46,8/−18,9 (nút THEO DÕI). Mọi SFX thấp hơn giọng ≥ 16 dB, không che từ khoá. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: lời bắt đầu ở 0,07 s cùng whoosh nhẹ, fade vào 10 ms không cắt âm tiết 'Bản'. 2 giây cuối: lời kêu gọi kết thúc ở 40,55 s; đuôi khoảng 1 s cuối im, fade ra 250 ms êm. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 17 cue phụ đề được 181 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (181 từ). Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (timeline --breath 0.15). Đọc lại cue đầu, cue năm 1974 (đã sửa lỗi 'tư' mồ côi trong vp/timeline.py) và cue cuối: ngắt sau dấu câu, không cắt giữa cụm số. |
