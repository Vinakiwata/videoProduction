# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-11-29T21:49:52+07:00 · **Chốt:** 2026-11-29T21:49:57+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:86442980d994` |
| `05_timeline/timeline.yaml` | `d922a544206e17bb` |
| `08_render/manifest.json` | `0f00328f1e901c2b` |
| `@channels/khi-kham-pha/sfx.yaml` | `d0aab48f9e89ed84` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 113.400s, tiếng 113.400s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 11 SFX đặt đúng khung của timeline: whoosh nhẹ @0, whoosh nhẹ @78, pop @217, pop @734, pop nhẹ @911, pop @1597, pop nhẹ @1778, pop nhẹ @1855, pop nhẹ @2627, pop @3227, click @3306. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (40 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -26.9 LUFS, giọng -16.4 LUFS — cần ≤ giọng − 3 LU (-19.4). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: tương quan chéo stem voice.wav với file từng đoạn (S01-01, S03-04, S06-02) cho lệch 0,0 ms. Video -c:v copy dài bằng tiếng (MIX-A03: 113,40 s). SFX đặt đúng khung (MIX-A05): 0,00 / 2,60 / 7,23 / 24,47 / 30,37 / 53,23 / 59,27 / 61,83 / 87,57 / 107,57 / 110,20 s, trùng cue hình đã kiểm ở cổng 05 và 07. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Không có âm nền khác: stem SFX chỉ có 11 tiếng ngắn. Đuôi 1 giây cuối −180 dBFS ở cả hai stem (im hẳn). Bản mix −14,0 LUFS, LRA 3,0 LU, đỉnh thực −1,8 dBFS; SFX to nhất thấp hơn giọng (MIX-A08 đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng cùng cửa sổ):<br>- whoosh nhẹ 0,00 s: −29,5 dBFS (ảnh bìa, chưa có lời);<br>- whoosh nhẹ 2,60 s: −33,5 / −20,5 (đã hạ vì trùng lời), nhà kho bay lên;<br>- pop 7,23 s: −30,2 / −16,0, con dấu đóng;<br>- pop 24,47 s: −34,2 / −18,7 (hạ), '× 100';<br>- pop nhẹ 30,37 s: −38,3 / −13,4 (hạ), 'gấp đôi!';<br>- pop 53,23 s: −30,2 / −48,7 — rơi vào chỗ ngừng trước lời chào, vẫn thấp hơn giọng câu kề ~14 dB, đánh dấu bong bóng lời chào bật;<br>- pop nhẹ 59,27 s: −38,3 / −21,2 (hạ), Khỉ thắc mắc;<br>- pop nhẹ 61,83 s: −34,3 / −18,8, 'Sai!';<br>- pop nhẹ 87,57 s: −34,3 / −24,8, câu chê của Amazon;<br>- pop 107,57 s: −34,2 / −17,5 (hạ), Khỉ vui;<br>- click 110,20 s: −46,0 / −17,1 (hạ), nút THEO DÕI.<br>Khi có lời, SFX thấp hơn giọng 9–29 dB; có điểm nhấn nhưng không đè từ khoá. 11 SFX trong 113,4 s (≤ 5 mỗi 10 s). |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (0–0,3 s −29,3 dB), fade vào 10 ms, lời vào lúc 1,0 s (1–2 s −16,5 dB); file giọng có lặng đầu (10 ms đầu −78 dBFS) nên không cắt chữ 'Để'. 2 giây cuối: CTA kết thúc khoảng 112,4 s (111,4–112,4 s −16,3 dB); đuôi 112,5–113,4 s −91 dB, fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 40 cue phụ đề được 439 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (439 từ) — phụ đề dùng chữ gốc 'SpaceX', 'Starlink', 'Amazon', 'Viasat', 'internet', không phải cách đọc. Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (vd. 2,667 / 8,733 / 14,100 / 29,800 / 54,733 / 92,500 s); đầu câu theo start_frame. Không dòng nào ngắt giữa 'trung tâm dữ liệu', 'Việt Nam', 'ranh giới', 'hai nghìn không trăm', 'ki lô oát' (luật có test). |
