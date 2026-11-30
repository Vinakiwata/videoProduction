# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-11-30T16:00:16+07:00 · **Chốt:** 2026-11-30T16:00:22+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:536366d8f44e` |
| `05_timeline/timeline.yaml` | `5f056df38802dca7` |
| `08_render/manifest.json` | `1c6d31938c36719e` |
| `@channels/khi-kham-pha/sfx.yaml` | `1d9b587406926545` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.5 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 133.667s, tiếng 133.666s, lệch 0.001s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 25 SFX đặt đúng khung của timeline: whoosh nhẹ @0, bubble @51, whoosh nhẹ @118, pop @218, click @345, whoosh nhẹ @510, pop @686, click @833, pop nhẹ @961, click @1183, pop @1422, bubble @1610, pop @1874, whoosh nhẹ @1957, click @2235, bubble @2501, pop @2719, click @2781, click @3118, bubble @3189, pop @3408, bubble @3601, pop @3689, pop @3825, click @3917. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (47 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -27.0 LUFS, giọng -16.5 LUFS — cần ≤ giọng − 3 LU (-19.5). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 1,05 s (đoạn S01-01 bắt đầu khung 30 = 1,00 s + lặng đầu 0,06 s của file) và lời cuối ở 132,66 s, đuôi im tới 133,67 s. Video -c:v copy dài bằng tiếng (MIX-A03: 133,7 s, 4010 khung). 25 SFX đặt đúng khung (MIX-A05): 0,00 / 1,70 / 3,93 / 7,27 / 11,50 / 17,00 / 22,87 / 27,77 / 32,03 / 39,43 / 47,40 / 53,67 / 62,47 / 65,23 / 74,50 / 83,37 / 90,63 / 92,70 / 103,93 / 106,30 / 113,60 / 120,03 / 122,97 / 127,50 / 130,57 s, trùng cue hình đã kiểm ở cổng timeline và trình chiếu. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Không có âm nền khác: stem SFX chỉ có 25 tiếng ngắn. Đuôi 1 giây cuối −180 dBFS ở cả hai stem (im hẳn). Bản mix −14,0 LUFS, LRA 2,7 LU, đỉnh thực −1,5 dBTP; SFX to nhất thấp hơn giọng (MIX-A08 đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng cùng cửa sổ, dBFS): whoosh 0,00 s −29,6 (ảnh bìa, chưa có lời); bubble 1,70 −31,6/−20,1 (đinh chìm); whoosh 3,93 −33,6/−16,9; pop 7,27 −30,3/−47,4 (lưới máy bay, rơi vào chỗ ngừng); click 11,50 −42,1/−13,4; whoosh 17,00 −33,6/−18,3; pop 22,87 −34,3/−12,1 ('16 tấn/m²'); click 27,77 −46,1/−15,1; pop nhẹ 32,03 −38,4/−14,2; click 39,43 −46,1/−16,8; pop 47,40 −30,3/−17,2; bubble 53,67 −31,6/−20,2 (khối thép chìm); pop 62,47 −34,3/−29,7; whoosh 65,23 −33,6/−14,6; click 74,50 −46,1/−24,5; bubble 83,37 −31,6 (ngừng); pop 90,63 −34,3/−17,4 (khay đá); click 92,70; click 103,93 −42,1/−14,8; bubble 106,30 −31,6/−16,2; pop 113,60 −34,3/−14,7; bubble 120,03; pop 122,97; pop 127,50 −30,3/−15,2; click 130,57 −46,1/−23,5. Khi trùng lời, SFX thấp hơn giọng 8–31 dB; không tiếng nào đè từ khoá. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (0–0,3 s −28,8 dB), fade vào 10 ms, lời vào lúc 1,05 s (1–2 s −17,2 dB); file giọng có lặng đầu ≥ 37 dB nên không cắt âm tiết 'Thả'. 2 giây cuối: CTA kết thúc ở 132,66 s; đuôi 1 s cuối −180 dB, fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép các cue phụ đề được 501 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (501 từ). Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (timeline ngắt theo lặng đo được); đầu câu theo start_frame. Không dòng nào ngắt giữa 'nhiều khoang', 'khoang kín nước', 'số phận của', 'nhiều lớp nước', 'cạnh hai mươi chín mét', 'gọi là', 'gần một nghìn' (luật mới, có test). |
