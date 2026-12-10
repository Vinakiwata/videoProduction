# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** ha-ma-mo-hoi-do
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-12-10T21:22:18+07:00 · **Chốt:** 2026-12-10T21:22:22+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:167bd39ad976` |
| `05_timeline/timeline.yaml` | `ff388b9dad105aac` |
| `08_render/manifest.json` | `ab377f6efb5ad022` |
| `@channels/khi-kham-pha/sfx.yaml` | `88fb6e825ec8a9fe` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.5 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 68.567s, tiếng 68.566s, lệch 0.001s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 5 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @667, pop @1133, pop @1764, click @1978. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (25 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -31.2 LUFS, giọng -16.7 LUFS — cần ≤ giọng − 3 LU (-19.7). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: stem voice.wav có lời đầu ở 0,04 s (lời vào ngay) và lời cuối ở 67,50 s, đuôi im tới 68,57 s. Video -c:v copy dài bằng tiếng (lint SẠCH). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (theo quyết định của chủ dự án cho kênh). Stem SFX chỉ có 5 tiếng ngắn. Bản mix −14,0 LUFS; đỉnh thật trong giới hạn −1,5 dBTP (lint đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng, dBFS): whoosh 0,00 −33,8/−16,2 (mở cùng câu móc); pop 22,23 −34,5/−13,9 (Khỉ thắc mắc 'Vì sao?'); pop 37,77 −34,5/−17,5 (Khỉ ngạc nhiên); pop 58,80 −34,5/−15,1 (Khỉ vui); click 65,93 −46,3/−24,0 (nút THEO DÕI). Mọi SFX thấp hơn giọng ≥ 17 dB, không che từ khoá. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: lời bắt đầu ở 0,04 s cùng whoosh nhẹ, fade vào 10 ms không cắt âm tiết 'Có'. 2 giây cuối: lời kêu gọi kết thúc ở 67,50 s; đuôi ~1 s im, fade ra 250 ms. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Ghép 25 cue phụ đề được 279 từ, trùng từng từ và đúng thứ tự với lời đọc (279 từ). Đọc lại cue 1 ('Có con vật đổ mồ hôi màu đỏ như máu.'), cue 2, cue 'Vì sao?', cue 'tia cực tím', cue cuối: ngắt sau dấu câu. Một chỗ ngắt chưa đẹp 'lớp kem / chống nắng' — vẫn đọc hiểu, ghi vào việc cải thiện. |
