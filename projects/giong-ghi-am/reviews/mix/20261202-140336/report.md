# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** giong-ghi-am
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-02T14:03:36+07:00 · **Chốt:** 2026-12-02T14:03:41+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:cee3f3018976` |
| `05_timeline/timeline.yaml` | `1c3fa7920668f020` |
| `08_render/manifest.json` | `a36f91d57962b33a` |
| `@channels/khi-kham-pha/sfx.yaml` | `1d9b587406926545` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.5 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 112.567s, tiếng 112.566s, lệch 0.001s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 10 SFX đặt đúng khung của timeline: whoosh nhẹ @0, whoosh nhẹ @30, pop @619, click @1375, pop @1618, click @1948, pop @2605, pop @2754, pop @3203, click @3288. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (42 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -27.0 LUFS, giọng -16.5 LUFS — cần ≤ giọng − 3 LU (-19.5). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 1,07 s (đoạn S01-01 bắt đầu khung 30 + lặng đầu file) và lời cuối ở 111,46 s, đuôi im tới 112,57 s. Video -c:v copy dài bằng tiếng (MIX-A03: 112,6 s, 3377 khung). 10 SFX đặt đúng khung (MIX-A05): 0,00 / 1,00 / 20,63 / 45,83 / 53,93 / 64,93 / 86,83 / 91,80 / 106,77 / 109,60 s, trùng cue hình đã kiểm ở cổng timeline và trình chiếu. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Không âm nền khác: stem SFX chỉ có 10 tiếng ngắn. Đuôi 1 giây cuối: giọng im hẳn, SFX im hẳn. Bản mix −14,0 LUFS, LRA 3,2 LU, đỉnh thực −1,5 dBFS (MIX-A02 đạt); SFX to nhất thấp hơn giọng (MIX-A08 đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −29,6 (ảnh bìa, chưa có lời); whoosh 1,00 −33,6/−15,7 (vào phòng ngủ); pop 20,63 −34,3/−26,7 ('hai con đường', rơi vào cuối hơi); click 45,83 −46,1/−13,1 (núm vặn); pop 53,93 −34,3/−12,6 ('thử: bịt tai rồi nói'); click 64,93 −42,1/−11,9 (tai giữa phóng to); pop 86,83 −34,3/−12,7 (Khỉ thích lắm); pop 91,80 −34,3/−13,3 (sóng rung); pop 106,77 −30,3/−17,6 (Khỉ vui); click 109,60 −46,1/−23,1 (nút THEO DÕI). Khi trùng lời, SFX thấp hơn giọng 8–34 dB; không tiếng nào đè từ khoá. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (−29,6 dB trong 0,4 s đầu), fade vào 10 ms, lời vào lúc 1,07 s; file giọng có lặng đầu ≥ 33 dB nên không cắt âm tiết 'Bạn'. 2 giây cuối: CTA kết thúc ở 111,46 s; đuôi 1,1 s cuối im hẳn, fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 42 cue phụ đề 09 được 446 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (446 từ). Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (0,34–0,56 s). Đọc lại cả 68 dòng: sau khi thêm 4 cụm NO_BREAK có test, không dòng nào ngắt giữa 'phát thanh', 'con đường', 'ghi âm', 'chấm điểm'. |
