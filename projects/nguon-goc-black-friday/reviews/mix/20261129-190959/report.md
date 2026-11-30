# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** nguon-goc-black-friday
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-11-29T19:09:59+07:00 · **Chốt:** 2026-11-29T19:10:04+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:ce8a812923a3` |
| `05_timeline/timeline.yaml` | `a3cbaab40bef1820` |
| `08_render/manifest.json` | `f500d5f67bf8729f` |
| `@channels/khi-kham-pha/sfx.yaml` | `d0aab48f9e89ed84` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.9 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 113.733s, tiếng 113.733s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 11 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @80, pop nhẹ @823, whoosh nhẹ @921, whoosh nhẹ @1415, whoosh nhẹ @1780, pop @2236, pop nhẹ @2438, pop nhẹ @2928, pop @3230, click @3317. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (39 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -26.9 LUFS, giọng -16.4 LUFS — cần ≤ giọng − 3 LU (-19.4). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: tương quan chéo stem voice.wav với file từng đoạn (S01-01, S01-02, S02-01) cho lệch 0,0 ms. Video -c:v copy dài bằng tiếng (MIX-A03: 113,73 s). SFX đặt đúng khung (MIX-A05): 0,00 / 2,67 / 27,43 / 30,70 / 47,17 / 59,33 / 74,53 / 81,27 / 97,60 / 107,67 / 110,57 s, trùng cue hình đã kiểm ở cổng 05 và 07. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Không có âm nền khác: stem SFX chỉ có 11 tiếng ngắn. Đuôi 1 giây cuối −180 dBFS (im hẳn). Bản mix −14,0 LUFS, LRA 2,5 LU, đỉnh −1,9 dBFS; SFX to nhất thấp hơn giọng (MIX-A08 đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng cùng cửa sổ):<br>- whoosh nhẹ 0,00 s: −29,5 dBFS (ảnh bìa, chưa có lời);<br>- pop 2,67 s: −34,2 / −18,7, nhãn % bật;<br>- pop nhẹ 27,43 s: −38,3 / −12,7, mốc 1981;<br>- whoosh nhẹ 30,70 s: −33,5 / −22,5, mây sét;<br>- whoosh nhẹ 47,17 s: −33,5 / −16,1, giá sụp;<br>- whoosh nhẹ 59,33 s: −33,5 / −22,4, đoàn xe chạy vào;<br>- pop 74,53 s: −34,2 / −15,2, Khỉ ngạc nhiên;<br>- pop nhẹ 81,27 s: −38,3 / −39,6 (rơi vào chỗ ngừng hơi, vẫn nhỏ hơn giọng câu kề trước 20 dB), X lên 'Big Friday';<br>- pop nhẹ 97,60 s: −38,3 / −16,4, X lên tin đồn;<br>- pop 107,67 s: −34,2 / −15,6, Khỉ thích;<br>- click 110,57 s: −46,0 / −17,2, nút đăng ký.<br>Khi có lời, SFX thấp hơn giọng 10–29 dB; có fade hai đầu nên không click. Dùng thư viện channels/khi-kham-pha/sfx.yaml chủ dự án đã nghe duyệt. |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (0–0,3 s −26,3 dBFS), fade vào 10 ms, lời vào lúc 1,0 s (1–2 s −12,5 dBFS); file giọng có 60 ms lặng đầu nên không cắt âm tiết. 2 giây cuối: CTA kết thúc khoảng 112,7 s; đuôi 1 s im (−180 dBFS), fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 39 cue phụ đề được 432 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (432 từ) — phụ đề dùng chữ gốc 'Black Friday', 'Philadelphia', không phải cách đọc. Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (vd. 2,067 / 8,167 / 26,533 / 46,933 / 65,300 / 78,767 s); đầu câu theo start_frame. Không dòng nào ngắt giữa 'nước Mỹ', 'cái tên', 'màu đen', 'cảnh sát', 'tháng chín' (luật có test). |
