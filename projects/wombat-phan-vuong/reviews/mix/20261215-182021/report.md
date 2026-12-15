# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** wombat-phan-vuong
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-15T18:20:21+07:00 · **Chốt:** 2026-12-15T18:20:24+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:d3893377485d` |
| `05_timeline/timeline.yaml` | `fb22507ecac8938b` |
| `08_render/manifest.json` | `12367f4ed8e49ecc` |
| `@channels/khi-kham-pha/sfx.yaml` | `b5e01e1c83167f7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.4 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 51.467s, tiếng 51.466s, lệch 0.001s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 8 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @97, pop @226, click @303, pop @714, pop @1038, pop @1224, click @1465. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (19 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -31.6 LUFS, giọng -17.1 LUFS — cần ≤ giọng − 3 LU (-20.1). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 0,05 s (S01-01 bắt đầu khung 0), lời cuối 50,41 s, tổng 51,47 s = 1544 khung. Toàn bài −14,0 LUFS, đỉnh −1,4 dBFS (ebur128 trên video.mp4). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −34,2/−19,4; pop 3,23 −30,9/−14,0; pop 7,53 −34,9/−15,6; click 10,10 −42,7/−12,3; pop 23,80 −34,9/−14,2; pop 34,60 −34,9/−15,9; pop 40,80 −30,9/−23,0; click 48,83 −46,7/−23,2. Mọi SFX thấp hơn giọng ≥ 7,9 dB, mix lint A08 SẠCH. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh nhẹ khung 0 dưới lời, lời bắt đầu 0,05 s (không im lặng đầu). Khoảng ngắt 45,0–46,0 s không lời trước teaser. 2 giây cuối: CTA kết 50,4 s, đuôi 1 s, fade ra 250 ms. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 19 cue phụ đề 09 được 211 từ, trùng từng từ và đúng thứ tự với 211 từ kịch bản (do_mix.py equal True). |
