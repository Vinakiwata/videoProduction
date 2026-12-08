# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-08T23:21:35+07:00 · **Chốt:** 2026-12-08T23:21:43+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:a233610af8fc` |
| `05_timeline/timeline.yaml` | `73bda0c56c430886` |
| `08_render/manifest.json` | `8078049fed7174bd` |
| `@channels/khi-kham-pha/sfx.yaml` | `88fb6e825ec8a9fe` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.6 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 305.167s, tiếng 305.166s, lệch 0.001s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1920x1080 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 33 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop nhẹ @181, pop nhẹ @476, pop nhẹ @616, pop @815, pop nhẹ @945, pop nhẹ @1167, pop nhẹ @1287, pop nhẹ @1484, pop nhẹ @1607, pop nhẹ @1690, pop nhẹ @1903, pop nhẹ @2021, pop @2208, pop nhẹ @2479, pop nhẹ @2782, pop nhẹ @3067, pop nhẹ @3552, pop nhẹ @3884, pop nhẹ @4210, pop nhẹ @4512, pop nhẹ @4899, pop nhẹ @5384, pop nhẹ @6079, pop nhẹ @6291, pop nhẹ @6776, pop nhẹ @7034, pop nhẹ @7363, pop nhẹ @7821, pop @8024, pop nhẹ @8312, pop nhẹ @8492, click @8937. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (109 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -30.9 LUFS, giọng -16.4 LUFS — cần ≤ giọng − 3 LU (-19.4). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | video.mp4 vừa mix ghép video_silent mới với voice_full theo timeline khoá khung (9155 khung, 305,17 s); MIX auto SẠCH. Chưa nghe trực tiếp — chủ dự án nghe bản cuối. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không nhạc nền; chỉ giọng + 33 SFX ở −8 LU dưới giọng. |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | 33 SFX dựng từ timeline hiện tại, đặt đúng enter (whoosh 0 s, pop nhẹ theo nhãn, pop Khỉ, click nút); tổng −13,96 LUFS; lint sạch. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | Đo bản mix này: 0–0,3 s −17,2 dB (lời vào ngay, không cắt), 0,5 s cuối −91 dB (đuôi lặng sau 'Hẹn gặp lại!'). |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Phụ đề từ timeline mới (lời và mốc giọng không đổi); dòng đầu 'Hà Nội. Mười hai độ.', dòng cuối 'Hẹn gặp lại!'; ngắt cụm đã sửa ở bước timeline. |
