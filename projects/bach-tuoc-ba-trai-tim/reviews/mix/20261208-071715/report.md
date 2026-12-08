# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** bach-tuoc-ba-trai-tim
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-08T07:17:15+07:00 · **Chốt:** 2026-12-08T07:17:18+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:f29ae0ce8340` |
| `05_timeline/timeline.yaml` | `ba1e06f24944ae27` |
| `08_render/manifest.json` | `b654a64a5ef8d4e4` |
| `@channels/khi-kham-pha/sfx.yaml` | `1d9b587406926545` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.5 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 50.467s, tiếng 50.466s, lệch 0.001s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 6 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @180, whoosh nhẹ @554, pop @719, pop @1311, click @1420. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (16 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -31.2 LUFS, giọng -16.7 LUFS — cần ≤ giọng − 3 LU (-19.7). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 0,07 s (móc 2 giây: lời vào ngay, không bìa tĩnh) và lời cuối ở 49,41 s, đuôi im tới 50,47 s. Video -c:v copy dài bằng tiếng (MIX-A03: 50,47 s, 1514 khung). 6 SFX đặt đúng khung (MIX-A05): whoosh 0,00 / pop 6,00 / whoosh 18,47 / pop 23,97 / pop 43,70 / click 47,33 s, trùng cue hình đã kiểm ở cổng timeline và trình chiếu. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Không âm nền khác: stem SFX chỉ có 6 tiếng ngắn. Đuôi cuối: giọng im, SFX im. Bản mix −14,0 LUFS, LRA 2,5 LU, đỉnh −1,5 dBFS (MIX-A02 đạt); SFX to nhất thấp hơn giọng (MIX-A08 đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −33,8/−18,3 (mở cùng câu móc, thấp hơn lời 15,5 dB, không che 'Bạch tuộc'); pop 6,00 −34,5/−13,9 (sơ đồ hai tim mang bật ra); whoosh 18,47 −33,8/−12,4 (bạch tuộc phun nước); pop 23,97 −34,5/−17,0 (Khỉ ngạc nhiên); pop 43,70 −34,5/−11,6 (Khỉ vui); click 47,33 −46,3/−20,5 (nút THEO DÕI). Khi trùng lời, SFX thấp hơn giọng 15–26 dB; không tiếng nào đè từ khoá. Có tiếng động ở đoạn 5–30 s (3 tiếng) theo bài học video trước. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: lời bắt đầu ở 0,07 s cùng whoosh nhẹ, fade vào 10 ms không cắt âm tiết 'Bạch' (mép đầu đoạn thấp hơn mức đoạn 76 dB). 2 giây cuối: lời kêu gọi kết thúc ở 49,41 s; đuôi 1,06 s cuối im, fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 16 cue phụ đề được 199 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (199 từ). Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (timeline --breath 0.4). Đọc lại cả 16 cue: ngắt sau dấu phẩy hoặc dấu hai chấm, không dòng nào ngắt giữa từ ghép. |
