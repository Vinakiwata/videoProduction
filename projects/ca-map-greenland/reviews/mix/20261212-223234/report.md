# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** ca-map-greenland
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-12T22:32:34+07:00 · **Chốt:** 2026-12-12T22:32:38+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:7669cf44552c` |
| `05_timeline/timeline.yaml` | `c11e059e1afa6452` |
| `08_render/manifest.json` | `1fb80ddee9b19fff` |
| `@channels/khi-kham-pha/sfx.yaml` | `b5e01e1c83167f7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.9 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 79.133s, tiếng 79.133s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 7 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @97, pop @250, whoosh @960, pop @1527, pop @2019, click @2296. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (30 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -28.9 LUFS, giọng -16.4 LUFS — cần ≤ giọng − 3 LU (-19.4). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 0,06 s và lời cuối ở 78,04 s, đuôi im tới 79,13 s. Video -c:v copy dài bằng tiếng (lint SẠCH). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (quyết định của chủ dự án). Stem SFX có 7 tiếng ngắn. Bản mix −13,93 LUFS; đỉnh thật trong giới hạn (lint đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh nhẹ 0,00 −33,5/−15,3; pop 3,23 −30,2/−14,8 (150 tuổi); pop 8,33 −30,2/−14,7 (Khỉ thắc mắc); whoosh 32,00 −31,5/−16,5 (đẩy vào mắt); pop 50,90 −34,2/−16,3 (Khỉ ngạc nhiên); pop 67,30 −30,2/−14,9; click 76,53 −46,0/−18,8. Mọi SFX thấp hơn giọng ≥ 15 dB, không đè từ khoá. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: lời bắt đầu ở 0,06 s cùng whoosh nhẹ, fade vào 10 ms không cắt âm tiết 'Con'. 2 giây cuối: lời kêu gọi kết thúc 78,04 s; đuôi ~1 s, fade ra 250 ms. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Ghép 30 cue phụ đề được 332 từ, trùng từng từ và đúng thứ tự với lời đọc (332 từ). Đọc lại cue 1, cue 'một thứ chưa từng thay đổi,', cue 'con mắt bé xíu kia.', cue thử bom, cue cuối: ngắt sau dấu câu, không tách cụm. |
