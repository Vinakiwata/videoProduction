# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** tom-tit-cu-dam
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-10T09:35:06+07:00 · **Chốt:** 2026-12-10T09:35:07+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:941346e73d77` |
| `04_voice/voice_manifest.yaml` | `c0dc8dffedf011d1` |
| `02_design/storyboard.yaml` | `c192eab7776f269d` |
| `01_script/script.yaml` | `7cbd7c2ed97e15a6` |
| `00_brief/brief.yaml` | `fcafee274203d5dc` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 12 đoạn, 12 khung, 22 cue, 5 SFX; tổng 1191 khung = 39.7s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 13 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng khung hình với giọng thật từng đoạn: không khung nào vào muộn hơn từ khoá > 0,5 s. Khung móc: tôm tít đấm nứt kính, chữ móc và nhãn loạt hiện sẵn ở khung 0, lời vào từ đầu (0–1,9 s). Bàn tay 2,17 s cùng câu 2, Khỉ ngạc nhiên 3,63 s cùng 'như viên đạn'; tốc độ 5,73 s; lò xo 9,53 s cùng 'yên ngựa'; móc giữa bài 13,70 s, Khỉ thắc mắc 13,93 s; bong bóng 16,63 s (trả lời móc); loé sáng 19,50 s; vỏ ốc 22,93 s; bể vỡ 1998 25,57 s (điều kinh ngạc nửa sau); lời mời 30,60 s, Khỉ vui 31,53 s; sứa 33,97 s; màn kết 36,57 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Không dùng nhạc nền (music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 5 SFX tự tổng hợp (whoosh, 3 pop, click). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,3, breath_scene_s 0,6, question_extra 0, tail_s 1,0: tổng 39,70 s (1191 khung) trên giọng 34,5 s, trong khung 35–42 s, nhịp thở tự nhiên (chỉ đạo 10/12 không rút ngắn). Đọc phụ đề 22 cue: đã sửa bộ ngắt dòng để không tách 'con / mồi', 'kính / bể' (thêm cặp không ngắt + test); ngắt sau dấu câu, không mồ côi số. Chủ dự án nghe nhịp ở bản cuối. |
