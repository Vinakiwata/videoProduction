# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** sang-cao-hon
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-08T12:42:33+07:00 · **Chốt:** 2026-12-08T12:42:34+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:ba7d7afe9c3c` |
| `04_voice/voice_manifest.yaml` | `8854e06d4eff16f5` |
| `02_design/storyboard.yaml` | `bbcfb92e0a6270eb` |
| `01_script/script.yaml` | `ffcb3d5f41f0f97d` |
| `00_brief/brief.yaml` | `e572e2c612345a6a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 11 đoạn, 15 khung, 29 cue, 4 SFX; tổng 1275 khung = 42.5s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 15 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S04-03-a hiện 3.9 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng khung hình với giọng thật từng đoạn: không khung nào vào muộn hơn từ khoá > 0,5 s. Khung móc: bạn nhỏ cạnh thước đo, chữ móc và nhãn loạt hiện sẵn ở khung 0, lời vào từ đầu (0–1,57 s). Buổi tối 'hụt gần 2 cm' 1,97 s cùng câu 2; Khỉ ngạc nhiên 3,23 s; 'thủ phạm: đĩa đệm' 5,30 s, cột sống hiện trên lưng 7,03 s ('đĩa đệm' cuối câu); sức nặng 9,20 s, đĩa bị ép 10,87 s; cộng cả cột sống 12,97 s; bạn nhỏ ngủ 17,63 s, đĩa phồng 19,43 s; giờ đầu 21,60 s; đo cùng giờ 25,83 s; phép thử 29,97 s; tập sau 34,37 s; màn kết 38,57 s. Phụ đề 29 cue ngắt sau dấu câu. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Không dùng nhạc nền (music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 4 SFX tự tổng hợp (whoosh, 2 pop, click). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,4, breath_scene_s 0,8, tail_s 1,0. Tổng 42,5 s (1275 khung) trên giọng 36,1 s — trong khung 35–45 s. Lời vào từ khung 0. Lặng: 0,4 s sau mỗi đoạn, 0,8 s giữa cảnh, thêm sau câu hỏi, 1 s đuôi. |
