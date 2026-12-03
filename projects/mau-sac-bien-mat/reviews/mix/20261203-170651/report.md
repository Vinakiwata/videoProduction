# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** mau-sac-bien-mat
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-03T17:06:51+07:00 · **Chốt:** 2026-12-03T17:06:59+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:6e0895891e64` |
| `05_timeline/timeline.yaml` | `d2b3cfb479b810f3` |
| `08_render/manifest.json` | `11a068b4cf200863` |
| `@channels/khi-kham-pha/sfx.yaml` | `1d9b587406926545` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.4 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 105.467s, tiếng 105.466s, lệch 0.001s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 7 SFX đặt đúng khung của timeline: whoosh nhẹ @0, whoosh nhẹ @30, pop @990, pop @1239, pop @2883, pop @2983, click @3072. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (36 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -27.0 LUFS, giọng -16.5 LUFS — cần ≤ giọng − 3 LU (-19.5). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 1,09 s (đoạn S01-01 bắt đầu khung 30 + lặng đầu file) và lời cuối ở 104,36 s, đuôi im tới 105,47 s. Trong phép thử (13,6–33,0 s) chỉ có các lời đếm ngắn ở đúng 18,0 / 23,0 / 28,0 s, còn lại im như timeline. Video -c:v copy dài bằng tiếng (MIX-A03: 105,47 s, 3164 khung). 7 SFX đặt đúng khung (MIX-A05): 0,00 / 1,00 / 33,00 / 41,30 / 96,10 / 99,43 / 102,40 s, trùng cue hình đã kiểm ở cổng timeline và trình chiếu. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Không âm nền khác: stem SFX chỉ có 7 tiếng ngắn. Đuôi 1 giây cuối: giọng im, SFX im. Bản mix −13,9 LUFS, LRA 6,4 LU (do các khoảng lặng có chủ đích của phép thử), đỉnh thực −1,4 dBFS (MIX-A02 đạt); SFX to nhất thấp hơn giọng (MIX-A08 đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −29,6 (ảnh bìa, chưa có lời); whoosh 1,00 −33,6/−14,0 (lời hứa); pop 33,00 −30,3/−19,5 ('chớp mắt!', sau phép thử); pop 41,30 −30,3/−26,1 (Khỉ ngạc nhiên); pop 96,10 −30,3/−28,4 (Khỉ thích lắm); pop 99,43 −30,3/−45,3 (Khỉ vui, rơi vào chỗ ngừng sau câu hỏi); click 102,40 −46,1/−23,4 (nút THEO DÕI). Khi trùng lời, SFX thấp hơn giọng; không tiếng nào đè từ khoá; không tiếng nào trong 20 giây phép thử (13,0–33,0 s). |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (−29,6 dB trong 0,4 s đầu), fade vào 10 ms, lời vào lúc 1,09 s; file giọng có lặng đầu ≥ 36,8 dB nên không cắt âm tiết 'Nhìn'. 2 giây cuối: CTA kết thúc ở 104,36 s; đuôi 1,1 s cuối im, fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 36 cue phụ đề được 351 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (351 từ) — phụ đề hiện 'Troxler', giọng đọc 'trốc xơ lơ'. Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật; lời đếm ngắn kéo vào khoảng lặng cho đủ 1 giây. Đọc lại cả 58 dòng: không dòng nào ngắt giữa 'hiệu ứng' hay 'đứng yên' (2 cụm NO_BREAK có test). |
