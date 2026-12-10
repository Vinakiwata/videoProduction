# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** tom-tit-cu-dam
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-10T09:49:37+07:00 · **Chốt:** 2026-12-10T09:49:39+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:334e042763d1` |
| `05_timeline/timeline.yaml` | `1bab85b0c484fdb6` |
| `08_render/manifest.json` | `dfbb0aad9d11cd91` |
| `@channels/khi-kham-pha/sfx.yaml` | `88fb6e825ec8a9fe` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.5 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 39.700s, tiếng 39.700s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 5 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @109, pop @418, pop @946, click @1113. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (13 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -31.3 LUFS, giọng -16.8 LUFS — cần ≤ giọng − 3 LU (-19.8). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 0,05 s (lời vào ngay đầu, không bìa tĩnh) và lời cuối ở 38,63 s, đuôi im tới 39,70 s. Video -c:v copy dài bằng tiếng (lint SẠCH). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Stem SFX chỉ có 5 tiếng ngắn. Bản mix −14,0 LUFS, LRA 2,7 LU; đỉnh thật đo bằng ebur128 −1,5 dBFS (lint đạt, không méo). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −33,9/−16,6 (mở cùng câu móc); pop 3,63 −30,6/−20,4 (Khỉ ngạc nhiên); pop 13,93 −34,6/−14,0 (Khỉ thắc mắc, móc giữa bài); pop 31,53 −34,6/−13,3 (Khỉ vui); click 37,10 −46,4/−26,7 (nút THEO DÕI). Mọi SFX thấp hơn giọng ≥ 10 dB, không che từ khoá. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: lời bắt đầu ở 0,05 s cùng whoosh nhẹ, fade vào 10 ms không cắt âm tiết 'Tôm'. 2 giây cuối: lời kêu gọi kết thúc ở 38,63 s; đuôi khoảng 1 s im, fade ra 250 ms êm. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép các cue phụ đề được 159 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (159 từ). Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (timeline --breath 0.3). Đọc lại cue đầu, cue câu hỏi ('trúng / con mồi hai lần?' — đã sửa bộ ngắt dòng), cue 1998 và cue cuối: ngắt sau dấu câu, không tách từ ghép. |
