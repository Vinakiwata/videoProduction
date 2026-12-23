# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** anh-dem-gop
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-23T13:04:01+07:00 · **Chốt:** 2026-12-23T13:04:02+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:379fe8928a63` |
| `04_voice/voice_manifest.yaml` | `e547b38bb9d43aff` |
| `02_design/storyboard.yaml` | `36ccc142545670e7` |
| `01_script/script.yaml` | `f6cf955cfd0bf958` |
| `00_brief/brief.yaml` | `466ea4ce092e0951` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 16 đoạn, 17 khung, 19 cue, 4 SFX; tổng 1762 khung = 58.733s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 21 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | SFX và hình khớp lời: whoosh khung 0 cùng khung móc; click 25,47 s khi nhãn 'xếp khớp, cộng sáng' hiện, đúng đầu câu 'Nó xếp các tấm cho khớp nhau'; pop 52,03 s khi nhãn 'Tập sau: Wi-Fi' hiện, đúng đầu câu tập sau; pop 56,1 s khi nút THEO DÕI hiện trong câu CTA. Khung 15 tấm vào 2,27 s đúng 'Khi bạn bấm nút'; tay run 7,40 s đúng 'Sao không chụp một tấm'; S04-03-b vào 43,5 s đúng 'nó chụp mười lăm tấm'; chốt khép vòng về cảnh khung đầu 48,6 s. Phụ đề ngắt ở dấu phẩy, không cắt giữa cụm trừ 'nằm ở bàn tay / đang run của bạn' (vẫn đọc liền được). |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (music rỗng) theo quyết định chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Theo nhịp chuẩn của loạt: breath 0,35 s giữa câu, 1,1 s khi đổi cảnh (S01→S02 11,2→12,3 s; S02→S03; S03→S04; S04→S05), 0 s trước khoảng lặng S05-02 0,6 s, đuôi 1,0 s. Tổng 58,7 s, trong ±15% của mục tiêu 60 s. |
