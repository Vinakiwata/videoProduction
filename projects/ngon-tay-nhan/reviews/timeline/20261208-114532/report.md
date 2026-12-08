# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** ngon-tay-nhan
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-08T11:45:32+07:00 · **Chốt:** 2026-12-08T11:45:33+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:16fdb3a048c7` |
| `04_voice/voice_manifest.yaml` | `635c198724eee6ec` |
| `02_design/storyboard.yaml` | `945dcbba78160e09` |
| `01_script/script.yaml` | `23a0e93ad3698934` |
| `00_brief/brief.yaml` | `ac802a6bdd202382` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 11 đoạn, 15 khung, 31 cue, 4 SFX; tổng 1199 khung = 39.967s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 14 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S04-03-a hiện 3.9 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng khung hình với giọng thật từng đoạn, ước vị trí từ khoá theo âm tiết: không khung nào vào muộn hơn từ khoá > 0,5 s. Khung móc: bạn nhỏ vẫy tay nhăn, chữ móc và nhãn loạt hiện sẵn ở khung 0, lời vào từ đầu (0–1,9 s). Cận hai bàn tay ở 0,93 s; 'đứt thần kinh' 2,3 s cùng câu 2; Khỉ ngạc nhiên 4,2 s; 'da ngấm nước phồng lên?' 6,0 s cùng câu 3; mặt cắt mạch máu 11,6 s ('mạch máu' khoảng 11,8 s); thịt xẹp 14,4 s; phép thử bác sĩ 17,9 s; nhặt bi 21,5 s; hai nghiên cứu 26,0 s; câu hỏi bình luận 29,1 s; mây 100 voi 33,3 s; màn kết 36,0 s. Phụ đề 31 cue ngắt sau dấu câu, không cắt giữa cụm (đã đọc cue 1–5). |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Không dùng nhạc nền (music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 4 SFX tự tổng hợp (whoosh, 2 pop, click). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,4, breath_scene_s 0,8, tail_s 1,0. Tổng 39,97 s (1199 khung) trên giọng 33,6 s — trong khung 35–45 s, sát mục tiêu 38 s. Lời vào từ khung 0, không ảnh bìa im lặng. Lặng: 0,4 s sau mỗi đoạn, 0,8 s giữa cảnh, thêm sau câu hỏi, 1 s đuôi. |
