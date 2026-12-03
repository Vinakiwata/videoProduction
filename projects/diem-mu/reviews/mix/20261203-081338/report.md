# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** diem-mu
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-03T08:13:38+07:00 · **Chốt:** 2026-12-03T08:13:43+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:2a6d1512830b` |
| `05_timeline/timeline.yaml` | `d13ca16e91ff8700` |
| `08_render/manifest.json` | `9dca77b3a621f6ea` |
| `@channels/khi-kham-pha/sfx.yaml` | `1d9b587406926545` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 114.200s, tiếng 114.200s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 12 SFX đặt đúng khung của timeline: whoosh nhẹ @0, whoosh nhẹ @30, pop @289, pop @452, click @890, pop @1229, pop @1838, pop @2185, pop @2357, pop @2920, pop @3251, click @3333. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (41 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -26.8 LUFS, giọng -16.3 LUFS — cần ≤ giọng − 3 LU (-19.3). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 1,03 s (đoạn S01-01 bắt đầu khung 30 + lặng đầu file) và lời cuối ở 113,09 s, đuôi im tới 114,2 s. Khoảng lặng phép thử 69,1–72,1 s im đúng như timeline. Video -c:v copy dài bằng tiếng (MIX-A03: 114,2 s, 3426 khung). 12 SFX đặt đúng khung (MIX-A05): 0,00 / 1,00 / 9,63 / 15,07 / 29,67 / 40,97 / 61,27 / 72,83 / 78,57 / 97,33 / 108,37 / 111,10 s, trùng cue hình đã kiểm ở cổng timeline và trình chiếu. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Không âm nền khác: stem SFX chỉ có 12 tiếng ngắn. Đuôi 1 giây cuối: giọng im, SFX im. Bản mix −13,9 LUFS, LRA 2,8 LU, đỉnh thực −1,8 dBFS (MIX-A02 đạt); SFX to nhất thấp hơn giọng (MIX-A08 đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −29,4 (ảnh bìa, chưa có lời); whoosh 1,00 −33,4/−13,5 (vào phòng học); pop 9,63 −34,1/−17,9 (cây cọ); pop 15,07 −34,1/−13,4 ('võng mạc'); click 29,67 −45,9/−15,8 (vòng khoanh điểm mù); pop 40,97 −34,1/−17,2 (Khỉ ngạc nhiên); pop 61,27 −34,1/−14,0 (lời dặn phép thử); pop 72,83 −30,1/−20,6 ('chấm tròn biến mất!'); pop 78,57 −30,1/−35,6 (Khỉ thích lắm, rơi vào chỗ ngừng); pop 97,33 −34,1/−14,3 (thẻ bạch tuộc); pop 108,37 −30,1/−14,3 (Khỉ vui); click 111,10 −45,9/−25,4 (nút THEO DÕI). Khi trùng lời, SFX thấp hơn giọng 9–33 dB; không tiếng nào đè từ khoá; không tiếng nào trong khoảng lặng phép thử. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (−29,4 dB trong 0,4 s đầu), fade vào 10 ms, lời vào lúc 1,03 s; file giọng có lặng đầu ≥ 33,5 dB nên không cắt âm tiết 'Ngay'. 2 giây cuối: CTA kết thúc ở 113,09 s; đuôi 1,1 s cuối im, fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 41 cue phụ đề 09 được 444 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (444 từ) — phụ đề hiện 'Mariotte', giọng đọc 'ma ri ốt'. Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (0,32–0,54 s). Đọc lại cả 68 dòng: sau khi thêm 3 cụm NO_BREAK có test, không dòng nào ngắt giữa 'một phẩy năm', 'đường nét', 'chín Mặt Trăng'. |
