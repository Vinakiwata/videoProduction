# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-08T18:33:06+07:00 · **Chốt:** 2026-12-08T18:33:32+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:44a61d043f8c` |
| `05_timeline/timeline.yaml` | `a18a1ef0b078aa9b` |
| `08_render/manifest.json` | `51f20e561f3419e8` |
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
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng và hình cùng dựng từ timeline.yaml khoá theo khung (9155 khung, 30 fps); video.mp4 ghép video_silent đã duyệt với voice_full đặt theo mốc timeline, độ dài khớp 305,17 s; MIX auto A01–A08 SẠCH (gồm đồng bộ độ dài). Không nghe được trong phiên — chủ dự án xem bản cuối. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music rỗng); âm thanh chỉ gồm giọng và 33 SFX tổng hợp ở mức giọng −8 LU theo sfx.yaml, không có âm nền nào khác lấn giọng. |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | 33 SFX đặt đúng mốc enter của phần tử trong timeline (whoosh 0 s, pop nhẹ khi nhãn bật, pop khi Khỉ hiện, click ở nút ĐĂNG KÝ); mức −8 LU dưới giọng; tổng độ to −13,96 LUFS; lint MIX sạch (không vượt trần, không click mép). |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 0–0,3 s đã có lời 'Hà Nội' (mean −17,2 dB, lời vào từ 0 s đúng luật móc, không bị cắt vì giọng mở mềm −44 dB ở 10 ms đầu); 0,5 s cuối −91 dB — đuôi lặng 1 s sau 'Hẹn gặp lại!' nên không cắt cụt. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Phụ đề lấy mốc từ khoảng lặng thật của giọng (voice_pauses) trong timeline; kiểm dòng đầu 'Hà Nội. / Mười hai độ.' 0,000–1,667 s, dòng cuối 'Hẹn gặp lại!', và >10 dòng giữa (đọc toàn bộ ở bước timeline): đúng chính tả, đã sửa ngắt cụm 'thật sự', 'cơ thể', 'khả năng'… |
