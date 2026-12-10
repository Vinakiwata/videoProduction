# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** gau-tui-van-tay
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-10T15:15:54+07:00 · **Chốt:** 2026-12-10T15:15:59+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:ee3c16af2041` |
| `05_timeline/timeline.yaml` | `dad46faa295de591` |
| `08_render/manifest.json` | `31af712067d3cb7c` |
| `@channels/khi-kham-pha/sfx.yaml` | `88fb6e825ec8a9fe` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.5 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 100.567s, tiếng 100.566s, lệch 0.001s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 5 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @256, pop @664, pop @2720, click @2937. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (37 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -31.3 LUFS, giọng -16.8 LUFS — cần ≤ giọng − 3 LU (-19.8). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 0,08 s (lời vào ngay, không bìa tĩnh) và lời cuối ở 99,55 s, đuôi im tới 100,57 s. Video -c:v copy dài bằng tiếng (lint SẠCH). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Stem SFX chỉ có 5 tiếng ngắn. Bản mix −13,95 LUFS; đỉnh thật trong giới hạn −1,5 dBTP (lint đạt, không méo). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −33,9/−16,3 (mở cùng câu móc); pop 8,53 −34,6/−16,1 (Khỉ ngạc nhiên 'thú có túi'); pop 22,13 −34,6/−17,4 (Khỉ thắc mắc, câu hỏi 1); pop 90,67 −34,6/−13,8 (Khỉ vui); click 97,90 −46,4/−20,3 (nút THEO DÕI). Mọi SFX thấp hơn giọng ≥ 17 dB, không che từ khoá. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: lời bắt đầu ở 0,08 s cùng whoosh nhẹ, fade vào 10 ms không cắt âm tiết 'Gấu'. 2 giây cuối: lời kêu gọi kết thúc ở 99,55 s; đuôi ~1 s im, fade ra 250 ms êm. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 37 cue phụ đề được 439 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (439 từ), gồm câu teaser mới 'Tập sau: có loài ếch đóng băng cả mùa đông rồi sống lại.'. Đọc lại cue 1, cue 6, cue 17–18, cue 36 (teaser mới) và cue cuối: ngắt sau dấu câu, không tách từ ghép. |
