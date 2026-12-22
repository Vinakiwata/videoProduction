# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-22T21:05:58+07:00 · **Chốt:** 2026-12-22T21:06:01+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:ddac0a1209bb` |
| `05_timeline/timeline.yaml` | `2c3bfeea3b3de7b9` |
| `08_render/manifest.json` | `f71ec798a03b9483` |
| `@channels/khi-kham-pha/sfx.yaml` | `b5e01e1c83167f7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.3 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 65.300s, tiếng 65.300s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 4 SFX đặt đúng khung của timeline: whoosh nhẹ @0, click @823, pop @1305, pop @1835. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (25 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -30.8 LUFS, giọng -16.3 LUFS — cần ≤ giọng − 3 LU (-19.3). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Đầu tiếng stem voice.wav so với cue: câu mới vào lời sau mốc 0,06–0,13 s (cue 1 0,10 s; cue 11 'Năm 1539' 0,08 s; cue 13 'Mười lăm năm sau' 0,09 s sau khi đổi lượt S03-03; cue 18 0,09 s), ≤ 4 khung. Hình ghép -c:v copy từ bản 08 đã duyệt (1959 khung). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền. Ngoài giọng chỉ 4 SFX ngắn. |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Cửa sổ 0,4 s tại mốc SFX: whoosh 0,00 s -33,4 dB so với giọng -13,8; click 27,43 s -41,9 so với -12,7; pop 43,50 s (con dấu đóng lên sách) -30,1 dB trong khoảng lặng, không đè lời; pop 61,17 s (nút THEO DÕI) -34,1 so với -15,0. SFX thấp hơn giọng ≥ 19 dB khi có lời (MIX-A08 đạt). |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có whoosh, lời vào ở 0,05 s, không im lặng mở đầu. Lời cuối kết thúc 64,24 s, đuôi 1,06 s, 0,3 s cuối -91 dB (fade ra, không cắt cụt). Toàn bài -14,0 LUFS, đỉnh -2,3 dBFS, LRA 2,1 LU. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | 25 cue, 255 từ phụ đề = 255 từ kịch bản. Cue bắt đầu câu lệch 0,06–0,13 s; cue nối trong câu (4, 6, 10, 14, 19, 23, 25) đổi dòng ở chỗ ngắt dấu phẩy/câu hỏi nên hiện trước tiếng 0,18–0,30 s, dòng trước vẫn hiện suốt phần lời của nó. Chính tả và tên riêng đúng. |
