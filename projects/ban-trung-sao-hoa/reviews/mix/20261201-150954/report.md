# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** ban-trung-sao-hoa
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-01T15:09:54+07:00 · **Chốt:** 2026-12-01T15:09:59+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:8674f47fa5ed` |
| `05_timeline/timeline.yaml` | `dcc0a103bdd939e0` |
| `08_render/manifest.json` | `4481bee5639479fc` |
| `@channels/khi-kham-pha/sfx.yaml` | `1d9b587406926545` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 111.400s, tiếng 111.400s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 11 SFX đặt đúng khung của timeline: whoosh nhẹ @0, whoosh nhẹ @38, pop @406, pop @1063, pop @1173, pop @1900, pop @2154, click @2519, pop @2849, pop @3142, click @3250. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (41 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -27.0 LUFS, giọng -16.5 LUFS — cần ≤ giọng − 3 LU (-19.5). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 1,09 s (đoạn S01-01 bắt đầu khung 30 + lặng đầu file) và lời cuối ở 110,29 s, đuôi im tới 111,4 s. Video -c:v copy dài bằng tiếng (MIX-A03: 111,4 s, 3342 khung). 11 SFX đặt đúng khung (MIX-A05): 0,00 / 1,27 / 13,53 / 35,43 / 39,10 / 63,33 / 71,80 / 83,97 / 94,97 / 104,73 / 108,33 s, trùng cue hình đã kiểm ở cổng timeline và trình chiếu. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Không âm nền khác: stem SFX chỉ có 11 tiếng ngắn. Đuôi 1 giây cuối: giọng −77,2 dB, SFX im hẳn. Bản mix −13,9 LUFS, LRA 2,8 LU, đỉnh thực −1,8 dBFS (MIX-A02 đạt); SFX to nhất thấp hơn giọng (MIX-A08 đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −29,6 (ảnh bìa, chưa có lời); whoosh 1,27 −33,6/−15,6 (chữ đầu); pop 13,53 −34,3/−14,9 (huy hiệu 1); pop 35,43 −34,3/−13,3 ('+ 3'); pop 39,10 −34,3/−14,3 (huy hiệu 2); pop 63,33 −34,3/−37,9 ('203 ngày', rơi vào chỗ ngừng); pop 71,80 −34,3/−16,2 (huy hiệu 3); click 83,97 −42,1/−22,0 (nắn đường); pop 94,97 −34,3/−17,1 (Sao Hỏa đuổi kịp); pop 104,73 −34,3/−22,1 (Khỉ vui); click 108,33 −46,1/−20,8 (nút THEO DÕI). Khi trùng lời, SFX thấp hơn giọng 12–25 dB; không tiếng nào đè từ khoá. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (−29,6 dB trong 0,4 s đầu), fade vào 10 ms, lời vào lúc 1,09 s; file giọng có lặng đầu ≥ 34,9 dB nên không cắt âm tiết 'Sao'. 2 giây cuối: CTA kết thúc ở 110,29 s; đuôi 1 s cuối giọng −77 dB, fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 41 cue phụ đề 09 được 438 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (438 từ) — phụ đề hiện 'Perseverance', giọng đọc 'Pơ xơ vi rần'. Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (0,36–0,54 s). Đọc lại cả 67 dòng: sau khi thêm 5 cụm NO_BREAK có test, không dòng nào ngắt giữa 'Mặt Trời', 'Sao Hỏa', 'Trái Đất', 'ki lô mét', 'mỗi giây', 'theo dõi', 'uốn cong'. |
