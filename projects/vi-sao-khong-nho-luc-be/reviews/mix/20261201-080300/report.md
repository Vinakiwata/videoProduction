# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** vi-sao-khong-nho-luc-be
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-01T08:03:00+07:00 · **Chốt:** 2026-12-01T08:03:06+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:5d3ffbfcbaf0` |
| `05_timeline/timeline.yaml` | `a011c2ca356c1fcf` |
| `08_render/manifest.json` | `3c0f1c022574994d` |
| `@channels/khi-kham-pha/sfx.yaml` | `1d9b587406926545` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.7 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 112.433s, tiếng 112.433s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 15 SFX đặt đúng khung của timeline: whoosh nhẹ @0, whoosh nhẹ @34, click @240, click @416, pop @541, pop @820, pop @1253, click @1669, pop @2002, pop @2379, pop @2710, pop @2915, pop @3039, pop @3184, click @3281. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (39 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -26.8 LUFS, giọng -16.3 LUFS — cần ≤ giọng − 3 LU (-19.3). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 1,02 s (đoạn S01-01 bắt đầu khung 30 = 1,00 s + lặng đầu của file) và lời cuối ở 111,41 s, đuôi im tới 112,43 s. Ghép với video 08 vẽ lại người (1/12/2026); tiếng không đổi: manifest chỉ khác video_sha256, mọi đầu vào giọng và SFX trùng mã băm bản trước. Video -c:v copy dài bằng tiếng (MIX-A03: 112,4 s, 3373 khung). 15 SFX đặt đúng khung (MIX-A05): 0,00 / 1,13 / 8,00 / 13,87 / 18,03 / 27,33 / 41,77 / 55,63 / 66,73 / 79,30 / 90,33 / 97,17 / 101,30 / 106,13 / 109,37 s, trùng cue hình đã kiểm ở cổng timeline và trình chiếu. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Không có âm nền khác: stem SFX chỉ có 15 tiếng ngắn. Đuôi 1 giây cuối −180 dBFS ở cả hai stem (im hẳn). Bản mix −14,0 LUFS, LRA 2,5 LU, đỉnh thực −1,7 dBFS (loudnorm tuyến tính); SFX to nhất thấp hơn giọng (MIX-A08 đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng cùng cửa sổ, dBFS): whoosh 0,00 −29,4 (ảnh bìa, chưa có lời); whoosh 1,13 −33,4/−12,8 (lịch); click 8,00 −41,9/−12,9 (não khoá); click 13,87 −45,9/−13,7; pop 18,03 −34,1/−16,9 (lịch 7 ngày); pop 27,33 −34,1/−16,7 (ảnh lạ); pop 41,77 −34,1/−33,5 (rơi vào chỗ ngừng); click 55,63 −45,9/−22,5; pop 66,73 −30,1/−34,5 (bong bóng từ, chỗ ngừng); pop 79,30 −34,1/−14,5; pop 90,33 −34,1/−12,9; pop 97,17 −34,1/−17,7 (bong bóng lời của bé); pop 101,30 −34,1/−12,1 (Khỉ thích lắm); pop 106,13 −30,1 (Khỉ vui, chỗ ngừng); click 109,37 −45,9/−21,0 (nút THEO DÕI). Khi trùng lời, SFX thấp hơn giọng 16–34 dB; không tiếng nào đè từ khoá. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (0–0,3 s −28,6 dB), fade vào 10 ms, lời vào lúc 1,02 s (1–2 s −14,2 dB); file giọng có lặng đầu ≥ 41 dB nên không cắt âm tiết 'Hơn'. 2 giây cuối: CTA kết thúc ở 111,41 s; đuôi 1 s cuối −180 dB, fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép các cue phụ đề được 425 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (425 từ). Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật; đầu câu theo start_frame. Không dòng nào ngắt giữa 'khoảnh khắc', 'hai mươi sáu em bé', 'tế bào thần kinh', 'sách không tên', 'nhiều chi tiết' (luật mới, có test). |
