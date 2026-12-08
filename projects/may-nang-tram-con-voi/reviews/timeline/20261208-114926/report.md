# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** may-nang-tram-con-voi
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-08T11:49:26+07:00 · **Chốt:** 2026-12-08T11:49:27+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:ee48d577cdcd` |
| `04_voice/voice_manifest.yaml` | `d79247614d22a775` |
| `02_design/storyboard.yaml` | `2faf17b2d354dc00` |
| `01_script/script.yaml` | `c27e7fc9b3087ad5` |
| `00_brief/brief.yaml` | `ca7311ab2cc657c0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 11 đoạn, 14 khung, 31 cue, 4 SFX; tổng 1232 khung = 41.067s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 15 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S04-03-a hiện 3.8 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng khung hình với giọng thật từng đoạn, ước vị trí từ khoá theo âm tiết: không khung nào vào muộn hơn từ khoá > 0,5 s. Khung móc: bạn nhỏ chỉ lên mây, chữ móc và nhãn loạt hiện sẵn ở khung 0, lời vào từ đầu (0–1,74 s). Cận mặt bạn nhỏ + mây có bóng voi 2,13 s cùng câu 2; Khỉ ngạc nhiên 3,53 s ('không hề rơi'); khối 1 km 5,70 s cùng câu 3, '500 tấn' 7,30 s ('năm trăm tấn' cuối câu); đàn voi + phép chia 9,33 s; kính lúp sợi tóc 13,0 s; giọt rơi 17,0 s; khí ấm 21,17 s; hạt mưa 25,3 s; câu hỏi 29,5 s; tập sau 33,7 s; màn kết 37,23 s. Phụ đề 31 cue ngắt sau dấu câu, không cắt giữa cụm. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Không dùng nhạc nền (music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 4 SFX tự tổng hợp (whoosh, 2 pop, click). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,4, breath_scene_s 0,8, tail_s 1,0. Tổng 41,07 s (1232 khung) trên giọng 34,8 s — trong khung 35–45 s, sát mục tiêu 40 s. Lời vào từ khung 0. Lặng: 0,4 s sau mỗi đoạn, 0,8 s giữa cảnh, thêm sau câu hỏi, 1 s đuôi. |
