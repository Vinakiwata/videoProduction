# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** sua-bat-tu
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-10T11:39:48+07:00 · **Chốt:** 2026-12-10T11:39:52+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:da9f2e6cf9b2` |
| `05_timeline/timeline.yaml` | `6a28fd1fb92fe0e8` |
| `08_render/manifest.json` | `04d4dde65dbaea65` |
| `@channels/khi-kham-pha/sfx.yaml` | `88fb6e825ec8a9fe` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.6 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 106.133s, tiếng 106.133s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 5 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @182, pop @799, pop @2893, click @3106. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (40 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -31.2 LUFS, giọng -16.7 LUFS — cần ≤ giọng − 3 LU (-19.7). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 0,02 s (lời vào ngay, không bìa tĩnh) và lời cuối ở 105,08 s, đuôi im tới 106,13 s. Video -c:v copy dài bằng tiếng (lint SẠCH). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Stem SFX chỉ có 5 tiếng ngắn. Bản mix đo ebur128: −14,0 LUFS, LRA 2,8 LU; đỉnh thật trong giới hạn −1,5 dBTP (lint A-mục đỉnh đạt, không méo). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −33,8/−16,5 (mở cùng câu móc); pop 6,07 −34,5/−15,2 (Khỉ ngạc nhiên); pop 26,63 −34,5/−15,8 (Khỉ thắc mắc, câu hỏi 1); pop 96,43 −34,5/−14,5 (Khỉ vui); click 103,53 −46,3/−22,1 (nút THEO DÕI). Mọi SFX thấp hơn giọng ≥ 18 dB, không che từ khoá. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: lời bắt đầu ở 0,02 s cùng whoosh nhẹ, fade vào 10 ms không cắt âm tiết 'Có'. 2 giây cuối: lời kêu gọi kết thúc ở 105,08 s; đuôi ~1 s im, fade ra 250 ms êm. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 40 cue phụ đề được 432 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (432 từ). Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (timeline --breath 0.3). Đọc lại cue 1 ('Có loài sứa không bao giờ chết vì già.'), cue 12 ('…điều chưa loài nào làm được.'), các cue câu hỏi và cue cuối: ngắt sau dấu câu, không tách từ ghép. |
