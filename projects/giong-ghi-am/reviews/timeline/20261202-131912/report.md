# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** giong-ghi-am
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-02T13:19:12+07:00 · **Chốt:** 2026-12-02T13:19:13+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:4f8466e50da3` |
| `04_voice/voice_manifest.yaml` | `fd65af817d81bf25` |
| `02_design/storyboard.yaml` | `693a1f5884c209d2` |
| `01_script/script.yaml` | `f61c2bc685db1ae5` |
| `00_brief/brief.yaml` | `b78fd9fb905ac059` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 25 đoạn, 27 khung, 74 cue, 10 SFX; tổng 3377 khung = 112.567s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 42 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S05-03-a hiện 3.5 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng cue (khung) với giọng thật từng đoạn, ước vị trí từ khoá theo âm tiết trên thời lượng đo được: không cue nào vào muộn hơn từ khoá > 0,5 s. Đúng lúc: đường không khí S02-02 1,47 s ('không khí' khoảng 1,6 s); hai đường S02-01 1,4 và 1,7 s sau 'hai con đường' (khoảng 2,0 s, vào sớm); lời 'lộ cả sự hồi hộp' S04-04-b 4,13 s đúng lúc 'để lộ cả' (khoảng 4,1 s), sóng rung vào 3,17 s; giọng cài lén tô cam S04-02-b 3,9 s trước 'có lén cài giọng' (khoảng 4,4 s); Khỉ ngạc nhiên S03-04 2,17 s ('cơ nhỏ nhất' khoảng 2,1 s); Khỉ thích lắm S04-03 2,0 s ('hay hơn' khoảng 2,2 s); bình luận S05-02 1,83 s và Khỉ vui 2,2 s ('Bình luận cho Khỉ' khoảng 2,5 s); nút THEO DÕI S05-03 0,83 s. Vào sớm 1–2 s (người xem đọc trước, giọng xác nhận sau): 'đây là giọng mình sao?' S01-01 0,93 s so với khoảng 2,7 s; 'to lên tới 20 dB' S03-03 1,23 s so với khoảng 2,9 s; 'giọng bạn bè vẫn nghe' S05-01 1,27 s so với khoảng 2,6 s. 10 SFX gắn đúng lượt bật của phần tử, không rơi vào giữa từ khoá. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 10 SFX tự tổng hợp. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,45 (giữa hai câu liền mạch, trong dải 0,25–0,5 s), breath_scene_s 0,8 (giữa cảnh), question_extra_s 0,1 (sau câu hỏi S01-01, S03-01, S04-01, S05-02), tail_s 1,0. Rút từ mặc định 0,6/0,9 vì video có 24 đoạn: tổng 112,6 s (3377 khung) trên giọng 99,3 s, lặng chèn 13,3 s gồm 1 s ảnh bìa và 1 s đuôi. Ngừng trong câu giữ nguyên theo giọng (0,34–0,56 s ở dấu phẩy/chấm/hai chấm). Không chỗ hẫng: khoảng lặng dài nhất 0,9 s là giữa cảnh có crossfade; không chỗ dồn: mọi câu có ≥ 0,45 s trước câu kế. Phụ đề 42 cue đọc lại hết, đã thêm 4 cặp không ngắt (phát thanh, con đường, ghi âm, chấm điểm) kèm test. |
