# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** buou-lac-da
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-15T11:38:07+07:00 · **Chốt:** 2026-12-15T11:38:10+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:68d1cb5bec51` |
| `05_timeline/timeline.yaml` | `3c9172896d1c9e1c` |
| `08_render/manifest.json` | `2f1b283b21242a9d` |
| `@channels/khi-kham-pha/sfx.yaml` | `b5e01e1c83167f7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.4 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 54.400s, tiếng 54.400s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 10 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @62, pop @131, click @184, pop @428, whoosh @572, click @916, pop @1027, pop @1370, click @1555. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (25 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -29.3 LUFS, giọng -16.8 LUFS — cần ≤ giọng − 3 LU (-19.8). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: lời đầu 0,07 s, lời cuối 53,32 s, đuôi tới 54,40 s. Video -c:v copy (lint SẠCH). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (quyết định của chủ dự án). 10 SFX ngắn. Bản mix −14,0 LUFS; đỉnh trong giới hạn (lint đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh nhẹ 0,00 −33,9/−16,1; pop 2,07 −34,6/−16,6; pop 4,37 −34,6/−21,4; click 6,13 −42,4/−16,9; pop 14,27 −34,6/−13,2; whoosh 19,07 −31,9/−13,6; click 30,53 −46,4/−18,2; pop 34,23 −34,6/−16,3; pop 45,67 −30,6/−18,5; click 51,83 −46,4/−23,1. Mọi SFX thấp hơn giọng ≥ 12 dB. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: lời vào 0,07 s cùng whoosh nhẹ. 2 giây cuối: lời kêu gọi kết thúc 53,32 s; đuôi ~1 s, fade ra 250 ms. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Ghép 25 cue phụ đề được 223 từ, trùng từng từ và đúng thứ tự với lời đọc (223 từ). Đọc lại cue đầu, 'Sai!', 'Bí mật nằm trong từng giọt máu.', cue cuối. |
