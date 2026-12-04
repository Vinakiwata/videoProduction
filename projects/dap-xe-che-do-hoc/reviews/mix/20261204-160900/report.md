# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** dap-xe-che-do-hoc
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-04T16:09:00+07:00 · **Chốt:** 2026-12-04T16:09:04+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:e546503de5d3` |
| `05_timeline/timeline.yaml` | `65238bdc972377cf` |
| `08_render/manifest.json` | `b6dcd16aa7d80934` |
| `@channels/khi-kham-pha/sfx.yaml` | `1d9b587406926545` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 56.467s, tiếng 56.466s, lệch 0.001s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 4 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @983, pop @1503, click @1598. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (18 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -30.9 LUFS, giọng -16.4 LUFS — cần ≤ giọng − 3 LU (-19.4). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 0,02 s (móc 2 giây: lời vào ngay khung 0, không bìa tĩnh) và lời cuối ở 55,37 s, đuôi im tới 56,47 s. Video -c:v copy dài bằng tiếng (MIX-A03: 56,47 s, 1694 khung). 4 SFX đặt đúng khung (MIX-A05): whoosh 0,00 / pop 32,77 / pop 50,10 / click 53,27 s, trùng cue hình đã kiểm ở cổng timeline và trình chiếu. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Không âm nền khác: stem SFX chỉ có 4 tiếng ngắn. Đuôi cuối: giọng im, SFX im. Bản mix −13,9 LUFS, LRA 3,0 LU, đỉnh −1,8 dBFS (MIX-A02 đạt); SFX to nhất thấp hơn giọng (MIX-A08 đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −33,5/−13,9 (mở cùng câu móc, thấp hơn lời 19,6 dB, không che 'Hai mươi phút'); pop 32,77 −34,2/−12,7 (Khỉ ngạc nhiên, thấp hơn lời 21,5 dB); pop 50,10 −30,2/−54,9 (Khỉ vui, rơi vào khoảng ngừng trước CTA); click 53,27 −46,0/−19,9 (nút THEO DÕI). Khi trùng lời, SFX thấp hơn giọng 19–26 dB; không tiếng nào đè từ khoá. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: lời bắt đầu ở 0,02 s cùng whoosh nhẹ, fade vào 10 ms không cắt âm tiết 'Hai' (mép đầu file giọng có lặng ngắn trước âm tiết). 2 giây cuối: CTA kết thúc ở 55,37 s; đuôi 1,1 s cuối im, fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 18 cue phụ đề được 225 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (225 từ). Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (timeline --breath 0.4). Đọc lại cả 18 cue: đã thêm cụm không ngắt 'nhớ bài' kèm test; không dòng nào ngắt giữa từ ghép. |
