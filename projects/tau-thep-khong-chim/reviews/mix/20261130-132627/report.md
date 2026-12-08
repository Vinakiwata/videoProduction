# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-11-30T13:26:27+07:00 · **Chốt:** 2026-11-30T13:26:31+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:31179c4b8e5e` |
| `05_timeline/timeline.yaml` | `92ce861f663331dc` |
| `08_render/manifest.json` | `f74536632a68d789` |
| `@channels/khi-kham-pha/sfx.yaml` | `1d9b587406926545` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.5 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 95.900s, tiếng 95.900s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 18 SFX đặt đúng khung của timeline: whoosh nhẹ @0, bubble @51, whoosh nhẹ @117, pop @225, click @338, whoosh nhẹ @517, pop nhẹ @776, click @997, pop @1227, bubble @1439, pop @1687, click @1838, bubble @2109, click @2331, bubble @2443, pop @2555, pop @2694, click @2783. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (32 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -26.9 LUFS, giọng -16.4 LUFS — cần ≤ giọng − 3 LU (-19.4). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời bắt đầu ở 1,0 s (khung 30) đúng start_frame S01-01, lời cuối tắt ở 94,81 s đúng speech_end S06-02 (94,9 s). Video -c:v copy dài bằng tiếng (MIX-A03: 95,9 s). SFX đặt đúng khung (MIX-A05): 0,00 / 1,70 / 3,90 / 7,50 / 11,27 / 17,23 / 25,87 / 33,23 / 40,90 / 47,97 / 56,23 / 61,27 / 70,30 / 77,70 / 81,43 / 85,17 / 89,80 / 92,77 s, trùng cue hình đã kiểm ở cổng 05 và 07. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Không có âm nền khác: stem SFX chỉ có 18 tiếng ngắn. Đuôi 1 giây cuối im hẳn ở cả hai stem. Bản mix −14,0 LUFS, LRA 2,7 LU, đỉnh −1,5 dBFS; SFX to nhất thấp hơn giọng (MIX-A08 đạt). Tiếng mới 'bubble' (công thức bubble có sẵn, 0,7 s, gain −3 dB, seed 7) thêm vào kho sfx.yaml của kênh; 5 file SFX đều bắt đầu và kết thúc ở 0 (không click hai đầu). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng cùng cửa sổ):<br>- whoosh nhẹ 0,00 s: −29,5 dBFS (ảnh bìa, chưa có lời);<br>- bubble 1,70 / 47,97 / 70,30 / 81,43 s: −31,5 / −14,3, −11,8, −15,7, −16,1 (đinh, khối thép, nước tràn, giấy bạc chìm);<br>- whoosh nhẹ 3,90 / 17,23 s: −33,5 / −14,7, −16,2 (tàu trượt vào, tàu hạ xuống);<br>- pop 7,50 s: −30,2 / −22,9 (lưới máy bay); pop 40,90 / 56,23 / 85,17 s: −34,2 / −18,9, −22,9, −21,9; pop 89,80 s: −30,2 / −16,6 (Khỉ vui);<br>- pop nhẹ 25,87 s: −38,3 / −14,4 (cân);<br>- click 11,27 / 61,27 / 77,70 s: −42,0 / −12,7, −21,1, −20,8; click 33,23 / 92,77 s: −46,0 / −16,0, −21,5.<br>Khi có lời, SFX thấp hơn giọng 7–29 dB (hạ thêm 4 dB vì trùng lời); bubble là tiếng to nhất nhưng vẫn dưới giọng ≥ 15 dB; không đè từ khoá số (số bật bằng hình). |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (0–0,3 s −28,7 dB), fade vào 10 ms, lời vào lúc 1,0 s (1–2 s −16,5 dB); file giọng có lặng đầu ≥ 42 dB nên không cắt âm tiết 'Thả'. 2 giây cuối: CTA tắt ở 94,81 s; đuôi 94,9–95,9 s im hẳn, fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép các khối phụ đề được 358 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (358 từ). Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (vd. 7,57 / 13,80 / 18,57 / 25,47 / 32,57 / 38,20 / 47,23 / 50,87 / 61,37 / 71,77 / 83,00 s); đầu câu theo start_frame. Không dòng nào ngắt giữa 'bên trong', 'hai bên', 'bao nhiêu', 'mét khối', 'máy bay', 'sức nặng', 'lực đẩy', 'không khí' (luật có test). |
