# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-11-29T15:06:05+07:00 · **Chốt:** 2026-11-29T15:06:10+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:8d20937a38e7` |
| `05_timeline/timeline.yaml` | `b8f0f1b3b3126be5` |
| `08_render/manifest.json` | `cdcdc460d27908b6` |
| `@channels/khi-kham-pha/sfx.yaml` | `d0aab48f9e89ed84` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.6 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 117.367s, tiếng 117.366s, lệch 0.001s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 9 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @101, whoosh nhẹ @455, whoosh nhẹ @813, pop @1093, pop nhẹ @1541, whoosh nhẹ @2602, pop @3343, click @3431. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (40 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -26.9 LUFS, giọng -16.4 LUFS — cần ≤ giọng − 3 LU (-19.4). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: tương quan chéo stem voice.wav với file từng đoạn (S01-01, S01-02, S02-01) cho lệch 0,0 ms. Video -c:v copy dài bằng tiếng (MIX-A03: hình 117,367 s, tiếng 117,366 s, lệch 0,001 s). SFX đặt đúng khung (MIX-A05): 0,00 / 3,37 / 15,17 / 27,10 / 36,43 / 51,37 / 86,73 / 111,43 / 114,37 s, trùng cue hình đã kiểm ở cổng 05 và 07. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], chủ dự án chốt 'Không dùng nhạc'). Không có âm nền khác: stem SFX chỉ có 9 tiếng ngắn. Đuôi 1 giây cuối −120 dBFS. Bản mix −14,0 LUFS, LRA 2,9 LU, đỉnh −1,6 dBFS; SFX to nhất thấp hơn giọng (MIX-A08 đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng cùng cửa sổ):<br>- whoosh nhẹ 0,00 s: −29,5 dBFS (ảnh bìa, chưa có lời);<br>- pop 3,37 s: −34,2 / −15,1, khi '400 tấn' bật;<br>- whoosh nhẹ 15,17 s: −33,5 / −15,7, ô tô chạy vào;<br>- whoosh nhẹ 27,10 s: −33,5 / −28,0 (rơi vào chỗ ngừng hơi giữa hai câu), dòng khí vẽ qua cánh;<br>- pop 36,43 s: −34,2 / −13,8, lực nâng mọc;<br>- pop nhẹ 51,37 s: −38,3 / −13,2, dấu X gạch hiểu lầm;<br>- whoosh nhẹ 86,73 s: −33,5 / −14,6, máy bay chạy đà;<br>- pop 111,43 s: −34,2 / −15,6, Khỉ reo;<br>- click 114,37 s: −46,0 / −16,8, nút đăng ký.<br>Mọi SFX thấp hơn giọng 5,5–29 dB (thấp nhất khoảng cách ở 27,10 s là lúc giọng đang ngừng), có fade hai đầu nên không click. Dùng lại thư viện channels/khi-kham-pha/sfx.yaml mà chủ dự án đã nghe duyệt ở video đầu. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (0–0,3 s −26,3 dBFS), fade vào 10 ms, lời vào lúc 1,0 s (1–2 s −13,3 dBFS); file thu còn 60 ms lặng đầu nên không cắt âm tiết. 2 giây cuối: CTA kết thúc khoảng 116,4 s; đuôi 1 s im (−120 dBFS), fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 40 cue phụ đề được 447 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (447 từ). Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (vd. 4,300 / 12,067 / 35,700 / 52,767 / 81,000 / 103,133 s); đầu câu theo start_frame. Không dòng nào ngắt giữa 'ki lô mét', 'ba trăm', 'so với', 'sức nặng', 'không phải' (luật có test). |
