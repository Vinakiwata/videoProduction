# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** kien-khong-tac-duong
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-11-30T11:58:27+07:00 · **Chốt:** 2026-11-30T11:58:31+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:40e17aa74e7c` |
| `05_timeline/timeline.yaml` | `7db26e2620a2fa7a` |
| `08_render/manifest.json` | `71d7f14dfe43d7e2` |
| `@channels/khi-kham-pha/sfx.yaml` | `d0aab48f9e89ed84` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.0 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 113.700s, tiếng 113.700s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 14 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop nhẹ @80, pop @425, click @931, whoosh nhẹ @1039, pop nhẹ @1497, pop @1648, pop @1818, pop @2021, pop @2336, pop nhẹ @2714, pop nhẹ @3034, pop @3221, click @3316. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (38 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -26.7 LUFS, giọng -16.2 LUFS — cần ≤ giọng − 3 LU (-19.2). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: tương quan chéo stem voice.wav với file từng đoạn (S01-01, S03-01, S06-02) cho lệch 0,0 ms. Video -c:v copy dài bằng tiếng (MIX-A03: 113,7 s). SFX đặt đúng khung (MIX-A05): 0,00 / 2,67 / 14,17 / 31,03 / 34,63 / 49,90 / 54,93 / 60,60 / 67,37 / 77,87 / 90,47 / 101,13 / 107,37 / 110,53 s, trùng cue hình đã kiểm ở cổng 05 và 07. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Không có âm nền khác: stem SFX chỉ có 14 tiếng ngắn. Đuôi 1 giây cuối −180 dBFS ở cả hai stem (im hẳn). Bản mix −14,0 LUFS, LRA 2,6 LU, đỉnh thực −2,0 dBFS; SFX to nhất thấp hơn giọng (MIX-A08 đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng cùng cửa sổ):<br>- whoosh nhẹ 0,00 s: −29,3 dBFS (ảnh bìa, chưa có lời);<br>- pop nhẹ 2,67 s: −38,1 / −15,3 (dấu hỏi);<br>- pop 14,17 s: −34,0 / −21,3 (thẻ luật 4);<br>- click 31,03 s: −45,8 / −16,1 (đèn phanh đầu tiên);<br>- whoosh nhẹ 34,63 s: −33,3 / −13,8 (sóng tắc);<br>- pop nhẹ 49,90 s: −38,1 / −17,8 ('80% vẫn chạy');<br>- pop 54,93 / 60,60 / 67,37 s: −34,0 / −14,0, −11,9, −13,1 (lật thẻ 1, 2, 3);<br>- pop 77,87 s: −34,0 / −15,1 (kiến rơi vào ổ gà);<br>- pop nhẹ 90,47 / 101,13 s: −38,1 / −14,0, −13,4;<br>- pop 107,37 s: −30,0 / −17,1 (Khỉ vui);<br>- click 110,53 s: −45,8 / −23,6 (nút THEO DÕI).<br>Khi có lời, SFX thấp hơn giọng 13–31 dB (12/13 tiếng đã hạ thêm vì trùng lời); có điểm nhấn nhưng không đè từ khoá. 14 SFX trong 113,7 s (≤ 5 mỗi 10 s). |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (0–0,3 s −29,3 dB), fade vào 10 ms, lời vào lúc 1,0 s (1–2 s −15,3 dB); file giọng có lặng đầu ≥ 34 dB nên không cắt âm tiết 'Bạn'. 2 giây cuối: CTA kết thúc khoảng 112,6 s (111–112 s −15,4 dB); đuôi 112,8–113,7 s −91 dB, fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép các cue phụ đề được 433 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (433 từ). Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (vd. 3,13 / 7,86 / 18,86 / 30,43 / 37,43 / 42,26 / 47,30 / 69,13 s); đầu câu theo start_frame. Không dòng nào ngắt giữa 'hai mươi hai chiếc', 'nghìn con kiến', 'sóng tắc', 'cây số', 'phần trăm' (luật có test). |
