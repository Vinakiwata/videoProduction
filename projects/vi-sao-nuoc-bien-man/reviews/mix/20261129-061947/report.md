# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** vi-sao-nuoc-bien-man
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-11-29T06:19:47+07:00 · **Chốt:** 2026-11-29T06:19:50+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:0e0745dc66bd` |
| `05_timeline/timeline.yaml` | `4677f165ec8924de` |
| `08_render/manifest.json` | `7ed3e147c47d9b55` |
| `@channels/khi-kham-pha/sfx.yaml` | `d0aab48f9e89ed84` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.1 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 55.200s, tiếng 55.200s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 6 SFX đặt đúng khung của timeline: pop @140, lách tách nhẹ @457, nước chảy róc rách @528, pop nhẹ @954, whoosh nhẹ @1035, click @1563. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (20 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -26.9 LUFS, giọng -16.4 LUFS — cần ≤ giọng − 3 LU (-19.4). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Hình ghép bằng -c:v copy: mã băm luồng hình của 09_mix/video.mp4 trùng 08_render/video_silent.mp4 (đã duyệt, 1656 khung), nên mọi cue hình giữ nguyên khung của timeline. Giọng đặt tại mẫu round(start_frame/30·48000) cho cả 10 đoạn (S01-01 khung 30 = 1,000 giây … S05-02 khung 1529 = 50,967 giây); đo stem giọng: lời bắt đầu đúng 1,0 giây sau khung ảnh bìa. 6 SFX đặt đúng khung neo (MIX-A05): pop 140, lách tách nhẹ 457, róc rách 528, pop nhẹ 954, whoosh nhẹ 1035, click 1563. Lệch hình–tiếng 0 khung (sai số đặt mẫu < 1/1600 khung). Cập nhật 29/11/2026: ghép lại với video 08 mới (màn kết có nhãn AI, 29/11 06:20 chuyển thành dòng nhỏ sát mép dưới); luồng tiếng trùng mã băm với bản v2 chủ dự án đã nhận (giọng, SFX, mức không đổi). |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (chủ dự án chọn 28/11/2026; timeline music: []). Ngoài giọng chỉ có 6 SFX ngắn (0,02–1,5 giây) ở mức giọng − 8 LU + gain kho, hạ thêm 4 dB khi trùng lời; MIX-A08 đo SFX to nhất (cửa sổ 0,4 giây) thấp hơn giọng ≥ 3 LU. Không có âm nền nào khác lấn giọng. |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | SFX tự tổng hợp (vp/sfx.py); file nghe thử tieng_dong_nghe_thu_v1.wav gửi chủ dự án cùng bản mix v1. Mức đặt (LUFS mục tiêu): pop −28,3 (4,67 giây, trùng lời), lách tách nhẹ −31,3 (15,23 giây, trùng lời), róc rách −30,3 (17,6 giây, trùng lời), pop nhẹ −28,3 (31,8 giây), whoosh nhẹ −27,3 (34,5 giây), click −30,3 (52,1 giây, trùng lời); giọng −16,3 LUFS trước chuẩn hoá. Mỗi âm có fade 5 ms hai đầu nên không click; dựng lại tất định. Chủ dự án nghe bản mix v1 (cùng giọng, cùng 6 SFX, cùng mức với bản này) và trả lời 'chốt' ngày 28/11/2026 23:44. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | Lần soát đầu (bản v1) phát hiện lỗi: lời cuối S05-02 kéo tới ~54,1 giây trên video 54,2 giây, fade ra 250 ms đè chữ 'nhé'. Đã sửa tận gốc: timeline thêm đuôi 1 giây (--tail, chủ dự án chọn 23:50), dựng lại 05→09. Bản này (55,2 giây): 2 giây đầu là ảnh bìa im lặng 1 giây (fade vào 10 ms), lời đầu bắt đầu đúng 1,000 giây, không cụt; 2 giây cuối: lời dứt ~54,2 giây, màn kết im lặng tới 55,2 giây, fade ra 250 ms từ 54,95 giây chỉ nằm trên khoảng lặng. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cả 20 dòng phụ đề (dòng đầu 'Sông đổ ra biển toàn là nước ngọt.', dòng cuối lời kêu gọi S05-02) với kịch bản: chữ ghép lại của từng đoạn trùng y nguyên văn script cho cả 10 đoạn giọng, không sai chính tả; mốc đầu/cuối mỗi đoạn trùng đúng mốc giọng (lệch 0,000 giây). Ranh giới giữa hai dòng trong cùng đoạn đo với mức âm của giọng: lần soát đầu thấy 3 chỗ lệch 0,21–0,23 giây và 2 chỗ cắt giữa cụm ('li / ti', 'hàng triệu / năm') → đã sửa Tool 05 (ngắt sau dấu câu, kéo ranh giới về khoảng lặng thật). Bản này: 9/10 ranh giới nằm trong khoảng lặng (−47 đến −180 dB), chỗ còn lại 43,33 giây ('đáy biển ‖ cũng bổ sung', câu liền không dấu) cách khoảng lặng gần nhất 0,14 giây ≤ 0,2. Phụ đề 09 trùng 05 (MIX-A06). |
