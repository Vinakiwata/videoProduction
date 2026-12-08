# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** mui-trong-tam-mat
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-03T19:57:04+07:00 · **Chốt:** 2026-12-03T19:57:14+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:01c882ba612c` |
| `05_timeline/timeline.yaml` | `2ea1961f8cc49893` |
| `08_render/manifest.json` | `7d99758241ef71aa` |
| `@channels/khi-kham-pha/sfx.yaml` | `1d9b587406926545` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 127.967s, tiếng 127.966s, lệch 0.001s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 6 SFX đặt đúng khung của timeline: whoosh nhẹ @0, whoosh nhẹ @30, pop @436, pop @3505, pop @3649, click @3746. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (45 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -26.9 LUFS, giọng -16.4 LUFS — cần ≤ giọng − 3 LU (-19.4). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 1,09 s (đoạn S01-01 bắt đầu khung 30 + lặng đầu file) và lời cuối ở 126,91 s, đuôi im tới 127,97 s. Hai khoảng lặng phép thử (11,07–12,57 s và 28,07–29,57 s) im đúng timeline. Video -c:v copy dài bằng tiếng (MIX-A03: 127,97 s, 3839 khung). 6 SFX đặt đúng khung (MIX-A05): 0,00 / 1,00 / 14,53 / 116,83 / 121,63 / 124,87 s, trùng cue hình đã kiểm ở cổng timeline và trình chiếu. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Không âm nền khác: stem SFX chỉ có 6 tiếng ngắn. Đuôi 1 giây cuối: giọng im, SFX im. Bản mix −14,0 LUFS, LRA 2,4 LU, đỉnh thực −1,8 dBFS (MIX-A02 đạt); SFX to nhất thấp hơn giọng (MIX-A08 đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −29,5 (ảnh bìa, chưa có lời); whoosh 1,00 −33,5/−16,6 (câu móc); pop 14,53 −34,2/−15,3 (Khỉ ngạc nhiên); pop 116,83 −34,2/−21,4 (Khỉ thích lắm); pop 121,63 −34,2/−20,9 (Khỉ vui); click 124,87 −46,0/−24,4 (nút THEO DÕI). Khi trùng lời, SFX thấp hơn giọng 14–19 dB; không tiếng nào đè từ khoá; không tiếng nào trong hai khoảng lặng phép thử. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (−29,5 dB trong 0,4 s đầu), fade vào 10 ms, lời vào lúc 1,09 s; file giọng có lặng đầu ≥ 36,2 dB nên không cắt âm tiết 'Có'. 2 giây cuối: CTA kết thúc ở 126,91 s; đuôi 1,06 s cuối im, fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 45 cue phụ đề được 499 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (499 từ). Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật. Đọc lại cả 74 dòng: đã thêm 4 cụm không ngắt (có thể, khoa học, đeo kính, giấu đi) kèm test; không dòng nào ngắt giữa từ ghép. |
