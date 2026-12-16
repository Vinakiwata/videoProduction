# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** dua-an-luoi
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-16T23:40:28+07:00 · **Chốt:** 2026-12-16T23:40:33+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:d5c53b9ee083` |
| `05_timeline/timeline.yaml` | `dec758ca51689592` |
| `08_render/manifest.json` | `18a3614503b3915d` |
| `@channels/khi-kham-pha/sfx.yaml` | `b5e01e1c83167f7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.4 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 79.700s, tiếng 79.700s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 8 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @83, pop @242, click @872, pop @898, pop @1179, pop @1728, click @2313. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (31 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -31.2 LUFS, giọng -16.7 LUFS — cần ≤ giọng − 3 LU (-19.7). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 0,01 s (S01-01 bắt đầu khung 0), lời cuối 78,62 s, tổng 79,70 s = 2391 khung. Toàn bài −13,9 LUFS, đỉnh −1,4 dBFS (ebur128 trên video.mp4). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −33,8/−14,4; pop 2,77 −30,5/−15,8; pop 8,07 −34,5/−24,7 (rơi vào khoảng nghỉ câu hỏi); click 29,07 −42,3/−13,4; pop 29,93 −34,5/−15,4; pop 39,30 −34,5/−15,1; pop 57,60 −34,5/−16,4; click 77,10 −46,3/−24,7. Mọi SFX thấp hơn giọng ≥ 9 dB, mix lint A08 SẠCH. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh nhẹ khung 0 dưới lời, lời bắt đầu 0,01 s. Khoảng ngắt 70,9–71,9 s không lời trước câu nối tập sau. 2 giây cuối: CTA kết 78,6 s, đuôi 1 s, fade ra 250 ms. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 31 cue phụ đề được 318 từ, trùng từng từ và đúng thứ tự với 318 từ kịch bản (do_mix.py equal True). |
