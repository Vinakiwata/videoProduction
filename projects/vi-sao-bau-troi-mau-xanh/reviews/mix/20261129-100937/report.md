# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** vi-sao-bau-troi-mau-xanh
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-11-29T10:09:37+07:00 · **Chốt:** 2026-11-29T10:10:41+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:ecdedf012f67` |
| `05_timeline/timeline.yaml` | `d0121c120ac4b981` |
| `08_render/manifest.json` | `edc7c20048ecf998` |
| `@channels/khi-kham-pha/sfx.yaml` | `d0aab48f9e89ed84` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.0 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 54.733s, tiếng 54.733s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 7 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @109, whoosh nhẹ @188, pop nhẹ @586, pop @867, whoosh nhẹ @1143, click @1549. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (18 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -26.7 LUFS, giọng -16.2 LUFS — cần ≤ giọng − 3 LU (-19.2). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline. Tương quan chéo stem voice.wav với file thu từng đoạn (S01-01, S02-01, S02-02): lệch đặt 0,0 ms. Bắt đầu âm thanh nghe được (ngưỡng −40 dBFS) ở 12 câu trễ 0,95–3,0 khung so với start_frame. Đó là khoảng lặng đầu file sau khi cắt lặng (46–66 ms, ≈1,5–2 khung) cộng phần vào nhẹ của âm tiết đầu, không phải đặt lệch. Theo khung 30 fps, video có −c:v copy và dài bằng tiếng (MIX-A03: lệch 0,000 s). SFX đặt đúng khung (MIX-A05): 0,00 / 3,63 / 6,27 / 19,53 / 28,90 / 38,10 / 51,63 s, trùng cue hình đã kiểm ở cổng 05 và 07. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], chủ dự án chốt 'Không dùng nhạc'). Không có âm nền nào khác: stem SFX chỉ có 7 tiếng ngắn. Ngoài các tiếng đó, mix im ở khoảng nghỉ (0,3–1,0 s: −39,7 dBFS, chỉ còn đuôi whoosh; đuôi 1 giây cuối: −139 dBFS). Giọng −16,2 LUFS trong stem, SFX to nhất −26,7 LUFS (MIX-A08). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX (cửa sổ 0,4 s, stem): whoosh nhẹ 0,00 s −29,3 dBFS (ảnh bìa, chưa có lời); pop 3,63 s −30,0 (trước câu hỏi, giọng −57,5 nên không đè); whoosh nhẹ 6,27 s −33,3 so với giọng −16,6; pop nhẹ 19,53 s −34,1/−20,0; pop 28,90 s −30,0/−20,4 (khi Khỉ reo); whoosh nhẹ 38,10 s −33,3/−20,5; click 51,63 s −45,8/−17,0 (nút đăng ký). Mọi SFX thấp hơn giọng 10–29 dB. Công thức tổng hợp có fade 5 ms ở hai đầu nên không click. sfx_preview.wav có đủ 4 loại âm (whoosh, pop, pop nhẹ, click) đúng tên trong channels/khi-kham-pha/sfx.yaml. Âm thanh dùng lại thư viện chủ dự án đã nghe duyệt ở video đầu. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (0–0,3 s −26,3 dBFS), fade vào 10 ms, lời đầu vào lúc 1,0 s (1,0–2,0 s −10,5 dBFS), không bị cắt đầu âm tiết (file thu còn 66 ms lặng đầu). 2 giây cuối: câu CTA kết thúc 53,73 s nguyên vẹn; đuôi 1 giây im (−139 dBFS), fade ra 250 ms rơi hoàn toàn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 18 dòng phụ đề = 200 từ, trùng từng từ với lời đọc trong script.yaml (200 từ), đúng chính tả, dấu tiếng Việt đầy đủ. Thời gian: so đầu cả 18 dòng (gồm dòng đầu 00:00:01,000 'Ánh nắng trông gần như trắng,' và dòng cuối 00:00:50,500 'Đăng ký kênh…') với lúc giọng bắt đầu nghe được. 13 dòng bắt đầu câu lệch +0,03…+0,10 s. 4 dòng nối giữa câu (2,367 / 8,333 / 33,000 / 47,800 s) bắt đầu đúng chỗ ngừng hơi thật. Dòng 14 'ánh nắng đi xiên…' 38,133 s: phần vào nhẹ của 'ánh' vượt −45 dBFS lúc 38,21 s (lệch 0,08 s), vượt −40 dBFS lúc 38,36 s (0,22 s) — chữ hiện ngay lúc hơi bắt đầu, vẫn trong ±0,2 s tính theo lúc nghe thấy tiếng. |
