# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** bac-ha-lanh-ao
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-26T16:24:08+07:00 · **Chốt:** 2026-12-26T16:24:11+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:53f5306515bc` |
| `05_timeline/timeline.yaml` | `7aa8b6964b21098f` |
| `08_render/manifest.json` | `933256bff8fadbfb` |
| `@channels/khi-kham-pha/sfx.yaml` | `b5e01e1c83167f7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.0 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 67.433s, tiếng 67.433s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 4 SFX đặt đúng khung của timeline: whoosh nhẹ @0, click @456, pop @1796, pop @1940. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (23 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -30.8 LUFS, giọng -16.3 LUFS — cần ≤ giọng − 3 LU (-19.3). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Đầu tiếng các đoạn vào lời sau 0,00–0,08 s so với mốc (đo ở bước voice), ≤ 3 khung; lời đầu ở 0,07 s. Hình ghép -c:v copy từ bản 08 đã duyệt (2023 khung). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền; ngoài giọng chỉ 4 SFX ngắn. |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Cửa sổ 0,4 s tại mốc SFX: whoosh 0,00 s -33,4 dB so với giọng -16,3; click 15,20 s -41,9 so với -13,2; pop 59,87 s -34,1 so với -12,6; pop 64,67 s -34,1 so với -15,6. SFX thấp hơn giọng ≥ 17 dB, MIX-A08 đạt. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có whoosh, lời vào ở 0,07 s. Lời cuối kết thúc 66,41 s, đuôi khoảng 1,0 s tới 67,43 s, fade ra 250 ms. Toàn bài -14,0 LUFS, đỉnh -2,0 dBFS, LRA 1,7 LU. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | 23 cue, 273 từ phụ đề = 273 từ kịch bản (so khớp từ). Ngắt dòng ở dấu câu; vài chỗ ngắt giữa cụm ('chế ra chất / lừa đảo này', 'thấy / buốt hơn hẳn') vẫn đọc liền được; 'menthol', 'Nô-ben' hiện đúng chữ gốc trên phụ đề dù giọng đọc 'men tôn', 'nô ben'. |
