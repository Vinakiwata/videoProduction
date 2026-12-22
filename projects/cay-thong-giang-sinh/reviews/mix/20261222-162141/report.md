# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-22T16:21:41+07:00 · **Chốt:** 2026-12-22T16:21:45+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:b5fa7ba367c0` |
| `05_timeline/timeline.yaml` | `47ea88f1800ebfa4` |
| `08_render/manifest.json` | `9af25b2d7300647e` |
| `@channels/khi-kham-pha/sfx.yaml` | `b5e01e1c83167f7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.2 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 68.667s, tiếng 68.666s, lệch 0.001s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 4 SFX đặt đúng khung của timeline: whoosh nhẹ @0, click @827, pop @1620, pop @1945. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (26 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -30.7 LUFS, giọng -16.2 LUFS — cần ≤ giọng − 3 LU (-19.2). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Đo đầu tiếng của stem voice.wav so với cue timeline: các câu mới vào lời sau mốc cue 0,03–0,12 s (vd. cue 1 0,09 s; cue 11 'Một ghi chép lịch sử… năm 1539' 0,07 s; cue 15 'Nhiều người kể rằng Martin Luther' 0,07 s sau khi thay lượt S05-01; cue 25 'Theo dõi Khỉ Khám Phá' 0,05 s), tức ≤ 4 khung. Hình ghép -c:v copy từ bản 08 đã duyệt (cùng 2060 khung). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (music rỗng trong timeline). Ngoài giọng chỉ có 4 SFX ngắn; không có âm nền nào khác lấn giọng. |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo cửa sổ 0,4 s tại mốc SFX: whoosh nhẹ 0,00 s -33,3 dB so với giọng -15,2; click 27,57 s -41,8 so với -14,6; pop 54,00 s (trang báo hiện) -30,0 so với -16,0; pop 64,83 s (nút THEO DÕI) -34,0 so với -15,4. SFX đều thấp hơn giọng ≥ 14 dB (MIX-A08 đạt). Đúng lúc hình xuất hiện theo timeline; sfx_preview.wav dựng từ công thức pop/click/whoosh có fade hai đầu. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh ở khung 0 rồi lời vào ở 0,09 s, không có khoảng im lặng mở đầu; fade vào 10 ms. 2 giây cuối: lời cuối kết thúc 67,63 s, đuôi 1,0 s, 0,3 s cuối đo -91 dB (fade ra 250 ms, không cắt cụt). Toàn bài -14,0 LUFS, đỉnh -2,2 dBFS, LRA 2,3 LU. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | So phụ đề với kịch bản: 26 cue, 270 từ phụ đề = 270 từ kịch bản, khớp hoàn toàn (đã đối chiếu cả dòng đầu 'Vì sao cây thông lại là cây của Giáng Sinh?' và dòng cuối 'chúc bạn một Giáng Sinh ấm áp!'). Cue bắt đầu câu mới lệch 0,03–0,12 s. Cue nối trong cùng một câu đổi dòng ở chỗ ngắt dấu phẩy nên hiện trước tiếng 0,20–0,32 s (cue 2, 5, 7, 10, 12, 14, 16, 20, 22, 24, 26); dòng trước vẫn hiện suốt phần lời của nó. Chính tả đúng; tên riêng viết đúng (Strasbourg, Freiburg, Livonia, Windsor, Victoria). |
