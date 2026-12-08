# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** ao-giac-am-thanh
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-08T08:14:21+07:00 · **Chốt:** 2026-12-08T08:14:23+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:cb3f43b205ee` |
| `05_timeline/timeline.yaml` | `288b5a7f084baf5b` |
| `08_render/manifest.json` | `5a66174213ca72d1` |
| `@channels/khi-kham-pha/sfx.yaml` | `88fb6e825ec8a9fe` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.4 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 40.300s, tiếng 40.300s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 8 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @125, giọng nhiễu: S03-05 @154, giọng nhiễu: S03-05 @261, giọng nhiễu: S03-05 @480, pop @555, pop @1017, click @1113. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (12 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -20.4 LUFS, giọng -17.0 LUFS — cần ≤ giọng − 3 LU (-20.0). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 0,08 s (lời vào ngay, không bìa tĩnh) và lời cuối ở 39,23 s, đuôi im tới 40,3 s. Video -c:v copy dài bằng tiếng (MIX-A03: 40,3 s, 1209 khung). 8 SFX đặt đúng khung (MIX-A05): whoosh 0,00 / pop 4,17 / giọng nhiễu 5,13 / 8,70 / 16,00 / pop 18,50 / 33,90 / click 37,10 s, trùng cue hình đã kiểm ở cổng timeline và trình chiếu. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Âm khác ngoài giọng: 5 tiếng động ngắn và 3 lần giọng nhiễu (phần tương tác). Đuôi cuối: giọng im, SFX im. Bản mix −13,9 LUFS, LRA 3,1 LU, đỉnh −1,4 dBFS (MIX-A02 đạt); SFX to nhất thấp hơn giọng 3,4 LU (MIX-A08 đạt sau khi hạ giọng nhiễu từ +4 xuống +2 dB trong sfx.yaml — lần dựng đầu chỉ thấp hơn 1,4 LU). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Giọng nhiễu (phần tương tác) đo trên stem: cả ba lượt giống nhau từng mẫu (sai khác tối đa 0,0 — 'âm thanh y nguyên' là thật); dài 1,08 s như câu nguồn S03-05; đường bao 20 ms tương quan 0,89 với câu nguồn (còn nhịp 5 âm tiết); độ tuần hoàn (cao độ) giảm từ 0,70 xuống 0,07 (mất cao độ, mất thanh điệu); năng lượng dải 1–8 kHz tương đối cao hơn câu gốc (âm xì như ồn). Mức trung bình −23,0 LUFS so với giọng −17,0; nằm trong đoạn im nên không trùng lời và không phụ đề. Tiếng động khác (SFX / giọng, dBFS, cửa sổ 0,4 s): whoosh 0,00 −34,1/−18,3; pop 4,17 −34,8/−19,7 (Khỉ thắc mắc); pop 18,50 −34,8/−12,6 (Khỉ ngạc nhiên); pop 33,90 −34,8/−12,0 (Khỉ vui); click 37,10 −46,6/−16,4 — thấp hơn lời 14–30 dB, không đè từ khoá. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: lời bắt đầu ở 0,08 s cùng whoosh nhẹ, fade vào 10 ms không cắt âm tiết 'Não' (mép đầu đoạn thấp hơn mức đoạn 43,5 dB). 2 giây cuối: lời kêu gọi kết thúc ở 39,23 s; đuôi 1,07 s cuối im, fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 12 cue phụ đề được 140 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (140 từ). Không cue nào trong ba đoạn im (5,13–6,73 / 8,70–10,30 / 16,00–17,60 s) nên phụ đề không lộ đáp án lúc nghe. Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (timeline --breath 0.4). |
