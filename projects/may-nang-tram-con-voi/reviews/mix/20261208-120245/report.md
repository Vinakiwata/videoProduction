# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** may-nang-tram-con-voi
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-08T12:02:45+07:00 · **Chốt:** 2026-12-08T12:02:47+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:00430736074e` |
| `05_timeline/timeline.yaml` | `484d5128313a71f9` |
| `08_render/manifest.json` | `c9ecd53207d003f9` |
| `@channels/khi-kham-pha/sfx.yaml` | `88fb6e825ec8a9fe` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 41.067s, tiếng 41.066s, lệch 0.001s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 4 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @108, pop @929, click @1138. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (15 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -31.1 LUFS, giọng -16.6 LUFS — cần ≤ giọng − 3 LU (-19.6). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 0,08 s (lời vào ngay đầu, không bìa tĩnh) và lời cuối ở 40,00 s, đuôi im tới 41,07 s. Video -c:v copy dài bằng tiếng (lint SẠCH). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Stem SFX chỉ có 4 tiếng ngắn. Bản mix −13,9 LUFS, LRA 3,1 LU, đỉnh thật −1,8 dBTP. |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −33,7/−18,8 (mở cùng câu móc); pop 3,60 −34,4/−21,9 (Khỉ ngạc nhiên, lúc 'không hề rơi'); pop 30,97 −34,4/−12,6 (Khỉ vui khi mời bình luận); click 37,93 −46,2/−18,2 (nút THEO DÕI). Mọi SFX thấp hơn lời ≥ 12 dB, không che từ khoá; MIX-A08 đạt. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: lời bắt đầu ở 0,08 s cùng whoosh nhẹ, fade vào 10 ms không cắt âm tiết 'Một'. 2 giây cuối: lời kêu gọi kết thúc ở 40,00 s; đuôi 1,07 s cuối im, fade ra 250 ms êm. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 15 cue phụ đề được 166 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (166 từ). Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (timeline --breath 0.4). Đọc lại cue 1–3 và cue cuối: ngắt sau dấu câu, không cắt giữa cụm. |
