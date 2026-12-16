# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** bo-namib
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-17T00:48:31+07:00 · **Chốt:** 2026-12-17T00:48:36+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:6b3b4c7fecbb` |
| `05_timeline/timeline.yaml` | `267e5cf339a8a48c` |
| `08_render/manifest.json` | `8d6f123572190893` |
| `@channels/khi-kham-pha/sfx.yaml` | `b5e01e1c83167f7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.1 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 88.233s, tiếng 88.233s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 8 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @199, pop @566, pop @735, pop @1277, pop @1505, pop @2185, click @2568. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (32 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -30.9 LUFS, giọng -16.4 LUFS — cần ≤ giọng − 3 LU (-19.4). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Hình ghép bằng -c:v copy từ bản 08 đã duyệt, giọng đặt theo khung của timeline; tiếng bắt đầu 0,04 s, kết thúc 87,15 s trên tổng 88,23 s, khớp mốc timeline (tail 1,0 s). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền. |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | 8 SFX đo theo cửa sổ: thấp hơn giọng xung quanh 11–22 dB (whoosh −33,5 so với −14,4; các pop −30,2 đến −34,2; click −46,0). Mỗi âm rơi đúng lúc hình mới vào (bảng timeline đã duyệt); mix lint A08 SẠCH. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | Toàn bài fade vào 10 ms, fade ra 250 ms; câu cuối kết thúc 87,15 s, còn 1,08 s đuôi trước khi hết video. Tổng −14,0 LUFS, đỉnh −2,1 dBFS. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | So phụ đề với kịch bản bằng script: 346/346 từ trùng khớp (32 cue). Phụ đề viết 'sa mạc Namib' (đã sửa từ chữ phiên âm), 'Ma rốc' đúng chính tả Việt. |
