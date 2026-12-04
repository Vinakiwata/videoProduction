# Báo cáo kiểm duyệt — Mix âm thanh & ghép video

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `mix` · checklist "Kiểm duyệt mix âm thanh & ghép video" v3
- **Bắt đầu:** 2026-11-29T20:44:56+07:00 · **Chốt:** 2026-11-29T20:45:00+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `09_mix` | `dir:759f89de9325` |
| `05_timeline/timeline.yaml` | `c5ba6d233f51d337` |
| `08_render/manifest.json` | `47d1c3cc310d797b` |
| `@channels/khi-kham-pha/sfx.yaml` | `d0aab48f9e89ed84` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| MIX-A01 | Cấu trúc | Có video đã ghép và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 09_mix/video.mp4, 09_mix/subtitles.srt |
| MIX-A02 | Kỹ thuật | Độ to chuẩn YouTube −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.1 dBTP (tối đa -1). |
| MIX-A03 | Kỹ thuật | Hình và tiếng dài bằng nhau (lệch ≤ 1 khung) | Chặn | auto | ✅ Đạt | Hình 105.533s, tiếng 105.533s, lệch 0.000s (tối đa 0.034s). |
| MIX-A04 | Kỹ thuật | Định dạng video giữ nguyên sau khi ghép | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| MIX-A05 | Đồng bộ | Mọi SFX của timeline có trong bản mix đúng khung (không thiếu, không thừa) | Chặn | auto | ✅ Đạt | 7 SFX đặt đúng khung của timeline: whoosh nhẹ @0, pop @77, pop @598, pop nhẹ @1496, pop nhẹ @2271, pop @2976, click @3070. |
| MIX-A06 | Phụ đề | Phụ đề 09 trùng phụ đề timeline 05 | Chặn | auto | ✅ Đạt | Phụ đề 09 trùng 05 (37 dòng). |
| MIX-A07 | Cấu trúc | Bản mix dựng từ đúng video 08 và timeline hiện tại | Chặn | auto | ✅ Đạt | Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại. |
| MIX-A08 | Âm thanh | SFX không to hơn giọng (to nhất ≤ giọng − 3 LU, đo từ stems) | Nghiêm trọng | auto | ✅ Đạt | SFX to nhất (cửa sổ 0,4 giây) -26.7 LUFS, giọng -16.2 LUFS — cần ≤ giọng − 3 LU (-19.2). |
| MIX-C01 | Đồng bộ | Giọng khớp hình tại mọi điểm neo (lệch ≤ 2 khung) | Chặn | Claude | ✅ Đạt | Giọng đặt đúng mẫu theo timeline: tương quan chéo stem voice.wav với file từng đoạn (S01-01, S03-03, S06-02) cho lệch 0,0 ms. Video -c:v copy dài bằng tiếng (MIX-A03: 105,53 s). SFX đặt đúng khung (MIX-A05): 0,00 / 2,57 / 19,93 / 49,87 / 75,70 / 99,20 / 102,33 s, trùng cue hình đã kiểm ở cổng 05 và 07. |
| MIX-C02 | Âm thanh | Giọng luôn rõ hơn nhạc nền (nhạc thấp hơn giọng ≥ 12 dB khi có lời) | Chặn | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). Không có âm nền khác: stem SFX chỉ có 7 tiếng ngắn. Đuôi 1 giây cuối −180 dBFS ở cả hai stem (im hẳn). Bản mix −14,0 LUFS, LRA 2,4 LU, đỉnh thực −2,1 dBFS; SFX to nhất thấp hơn giọng (MIX-A08 đạt). |
| MIX-C03 | Âm thanh | SFX đúng lúc, đúng độ to, không giật tai | Nghiêm trọng | Claude | ✅ Đạt | Đo từng mốc SFX trên stem, cửa sổ 0,4 s (SFX / giọng cùng cửa sổ):<br>- whoosh nhẹ 0,00 s: −29,3 dBFS (ảnh bìa, chưa có lời);<br>- pop 2,57 s: −30,0 / −14,1, con dấu đóng xuống giấy phép;<br>- pop 19,93 s: −34,0 / −12,4 (đã hạ vì trùng lời), Khỉ ngạc nhiên ở 'sáu mươi lần';<br>- pop nhẹ 49,87 s: −34,1 / −16,8, Khỉ thắc mắc;<br>- pop nhẹ 75,70 s: −38,1 / −15,5, kế hoạch hiện ra;<br>- pop 99,20 s: −30,0 / −20,9, Khỉ vui mời bình luận;<br>- click 102,33 s: −45,8 / −18,0, nút THEO DÕI.<br>Khi có lời, SFX thấp hơn giọng 9–28 dB; có điểm nhấn nhưng không đè từ khoá. Tổng 7 SFX trong 105,5 s (thưa, ≤ 5 mỗi 10 s). |
| MIX-C04 | Âm thanh | Đầu/cuối video không có tiếng bị cắt cụt, có fade hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 2 giây đầu: whoosh móc ở khung 0 (0–0,3 s −29,3 dB), fade vào 10 ms, lời vào lúc 1,0 s (1–2 s −14,7 dB); file giọng có lặng đầu nên không cắt âm tiết 'Ngày'. 2 giây cuối: CTA kết thúc khoảng 104,5 s (103,5–104,5 s −16,0 dB); đuôi 104,6–105,53 s −91 dB, fade ra 250 ms rơi trọn vào phần im, không cụt chữ 'nhé'. |
| MIX-C05 | Phụ đề | Phụ đề khớp tiếng (lệch ≤ 0,2 giây) và đúng chính tả | Nghiêm trọng | Claude | ✅ Đạt | Chữ: ghép 37 cue phụ đề được 415 từ, trùng từng từ và đúng thứ tự với lời đọc trong script.yaml (415 từ) — phụ đề dùng chữ gốc 'SpaceX', 'Starmind', 'Amazon', 'Viasat', 'internet', 'chip', không phải cách đọc. Thời gian: ranh giới trong đoạn trùng chỗ ngừng thật (vd. 2,400 / 7,967 / 29,467 / 38,333 / 45,767 / 77,333 s); đầu câu theo start_frame. Không dòng nào ngắt giữa 'mỗi khi', 'ranh giới', 'ngày và đêm', 'hai nghìn không trăm', 'ki lô mét' (luật có test). |
