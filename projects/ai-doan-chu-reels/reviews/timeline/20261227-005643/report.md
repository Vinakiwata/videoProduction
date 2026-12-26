# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** ai-doan-chu-reels
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-27T00:56:43+07:00 · **Chốt:** 2026-12-27T00:56:44+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:06f8050aedef` |
| `04_voice/voice_manifest.yaml` | `6b0612a5832e629a` |
| `02_design/storyboard.yaml` | `9b8e80f627bc100a` |
| `01_script/script.yaml` | `40c5179c5984ad68` |
| `00_brief/brief.yaml` | `e8dad6b87e39dad1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 15 đoạn, 15 khung, 21 cue, 3 SFX; tổng 1854 khung = 61.8s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 21 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | SFX và hình khớp lời: pop khung 0 cùng ô gợi ý sáng; pop 55,70 s khi nhãn tập sau hiện; pop 59,17 s khi nút THEO DÕI hiện trong câu CTA. Khung đổi đúng lời theo phụ đề: màn trò chuyện 3,13 s 'Vậy AI viết cả bài văn thì sao?'; ba gợi ý 7,63 s 'Bàn phím đã học…'; kho chữ 12,73 s 'Chatbot học từ…'; đoàn tàu 17,20 s 'Nhưng nó không nghĩ sẵn cả câu'; mảnh chữ 22,23 s; tàu dài 26,03 s 'Một câu trả lời dài'; bảng điểm 30,63 s 'Mỗi lần đoán'; hai máy 35,30 s 'Có chút may rủi'; sai mà chắc 40,43 s; bàn phím = AI 45,63 s 'Tóm lại'; kiểm lại 50,83 s; tập sau 55,70 s; kết 58,77 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (music rỗng) theo quyết định chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Theo nhịp chuẩn của loạt: breath 0,35 s giữa câu, 1,1 s khi đổi cảnh, 0 s trước khoảng lặng S05-02 0,6 s, đuôi 1,0 s. Tổng 61,80 s (1854 khung, bản Reels câu cuối ngắn hơn), +3% so với mục tiêu 60 s, dưới giới hạn Shorts. |
