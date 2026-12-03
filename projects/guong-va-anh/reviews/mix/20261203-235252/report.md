# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** guong-va-anh
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-03T23:52:52+07:00 · **Chốt:** 2026-12-03T23:52:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:c00212a04b13` |
| `05_timeline/timeline.yaml` | `8be338fa87c0b1b6` |
| `08_render/manifest.json` | `f5f21658afcfa787` |
| `@channels/khi-kham-pha/sfx.yaml` | `1d9b587406926545` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.7 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 122.167s, tiếng 122.166s, lệch 0.001s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 6 SFX đặt đúng khung của timeline: whoosh nhẹ @0, whoosh nhẹ @30, pop @1481, pop @2030, pop @3480, click @3573. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (43 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -27.1 LUFS, giọng -16.6 LUFS — cần ≤ giọng − 3 LU (-19.6). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 1,04 s (đoạn S01-01 bắt đầu khung 30) và lời cuối ở 121,16 s, đuôi im tới 122,17 s. Video -c:v copy dài bằng tiếng (MIX-A03: 122,17 s, 3665 khung). 6 SFX đặt đúng khung (MIX-A05): 0,00 / 1,00 / 49,37 / 67,67 / 116,00 / 119,10 s, trùng cue hình đã kiểm ở cổng timeline và trình chiếu. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Không âm nền khác: stem SFX chỉ có 6 tiếng ngắn. Đuôi 1 giây cuối: giọng im, SFX im. Bản mix −13,9 LUFS, LRA 3,4 LU, đỉnh −1,7 dBFS (MIX-A02 đạt); SFX to nhất thấp hơn giọng (MIX-A08 đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −29,7 (ảnh bìa, chưa có lời); whoosh 1,00 −33,7/−16,5 (câu móc); pop 49,37 −34,4/−13,2 (Khỉ ngạc nhiên, giữa câu, thấp hơn lời 21 dB); pop 67,67 −34,4/−38,1 (thước đo chân mũi, rơi vào chỗ ngừng giữa hai cụm lời); pop 116,00 −34,4/−49,7 (Khỉ vui, ở khoảng ngừng sau câu hỏi); click 119,10 −46,2/−24,5 (nút THEO DÕI). Khi trùng lời, SFX thấp hơn giọng 17–22 dB; không tiếng nào đè từ khoá. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (−29,7 dB trong 0,4 s đầu), fade vào 10 ms, lời vào lúc 1,04 s; file giọng có lặng đầu ≥ 34,4 dB dưới mức đoạn nên không cắt âm tiết 'Soi'. 2 giây cuối: CTA kết thúc ở 121,16 s; đuôi 1,01 s cuối im, fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 43 cue phụ đề được 486 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (486 từ). Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật. Đọc lại cả 75 dòng: đã thêm 5 cụm không ngắt (đối xứng, quen thuộc, xem trước, tính được, người khác) kèm test; không dòng nào ngắt giữa từ ghép. |
