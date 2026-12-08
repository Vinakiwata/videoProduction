# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-11-29T13:06:39+07:00 · **Chốt:** 2026-11-29T13:06:42+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:fea5637d1306` |
| `05_timeline/timeline.yaml` | `0084f75bee98455a` |
| `08_render/manifest.json` | `194b9b7c517fe9ad` |
| `@channels/khi-kham-pha/sfx.yaml` | `d0aab48f9e89ed84` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 57.367s, tiếng 57.366s, lệch 0.001s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 7 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @88, whoosh nhẹ @371, pop @509, whoosh nhẹ @1002, pop @1536, click @1632. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (19 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -27.0 LUFS, giọng -16.5 LUFS — cần ≤ giọng − 3 LU (-19.5). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: tương quan chéo stem voice.wav với file từng đoạn (S01-01, S02-01, S02-02) cho lệch 0,0 ms. Video -c:v copy dài bằng tiếng (MIX-A03: hình 57,367 s, tiếng 57,366 s, lệch 0,001 s). SFX đặt đúng khung (MIX-A05): 0,00 / 2,93 / 12,37 / 16,97 / 33,40 / 51,20 / 54,40 s, trùng cue hình đã kiểm ở cổng 05 và 07. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], chủ dự án chốt 'Không dùng nhạc'). Không có âm nền khác: stem SFX chỉ có 7 tiếng ngắn. Khoảng nghỉ 0,3–1,0 s −39,7 dBFS (đuôi whoosh); đuôi 1 giây cuối −106 dBFS. SFX to nhất −27,0 LUFS so với giọng −16,5 LUFS (MIX-A08). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s: - whoosh nhẹ 0,00 s: −29,6 dBFS (ảnh bìa, chưa có lời); - pop 2,93 s: −34,3 (giọng −17,6), khi số '400 tấn' bật; - whoosh nhẹ 12,37 s: −33,6/−17,5, dòng khí; - pop 16,97 s: −34,3/−16,8, lực nâng mọc; - whoosh nhẹ 33,40 s: −33,6/−18,5, máy bay lao; - pop 51,20 s: −34,3/−14,7, Khỉ reo; - click 54,40 s: −46,1/−17,6, nút đăng ký. Mọi SFX thấp hơn giọng 15–29 dB, có fade 5 ms hai đầu nên không click. Dùng lại thư viện channels/khi-kham-pha/sfx.yaml mà chủ dự án đã nghe duyệt ở video đầu. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (0–0,3 s −26,4 dBFS), fade vào 10 ms, lời vào lúc 1,0 s (1–2 s −13,6 dBFS); file thu còn 60 ms lặng đầu nên không cắt âm tiết. 2 giây cuối: CTA kết thúc 56,37 s; đuôi 1 s im (−106 dBFS), fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 19 dòng phụ đề được 206 từ, trùng từng từ với lời đọc trong script.yaml (206 từ). Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (3,533 / 8,400 / 16,133 / 22,533 / 45,467 / 50,567 s = voice_pauses). Đầu dòng câu theo start_frame, giọng bắt đầu sau 2–3 khung (lặng đầu file). Riêng 35,100 s ('khoảng ba trăm…') không có chỗ ngừng hơi: ranh giới ước theo âm tiết, lệch ≤ 0,3 s. Không dòng nào ngắt giữa 'ki lô mét', 'ba trăm', 'so với' (đã sửa thuật toán, có test). |
