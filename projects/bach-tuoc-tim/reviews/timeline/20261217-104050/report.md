# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** bach-tuoc-tim
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-17T10:40:50+07:00 · **Chốt:** 2026-12-17T10:40:51+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:4e7ad0c5fb40` |
| `04_voice/voice_manifest.yaml` | `8e0aedef9ea5a650` |
| `02_design/storyboard.yaml` | `8084e9afc2c71589` |
| `01_script/script.yaml` | `11532e3cd3e09f7a` |
| `00_brief/brief.yaml` | `29d15d38ef240fd3` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 25 đoạn, 25 khung, 29 cue, 9 SFX; tổng 2535 khung = 84.5s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 28 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | So bảng SFX với phụ đề: whoosh 0,00 s cùng câu móc; pop 8,3 s là Khỉ thắc mắc lúc câu 'Bơi là lúc cơ thể cần máu nhất'; pop 15,1 s đúng 'ba quả tim'; whoosh 30,33 s đúng 'Nước phụt về sau'; pop 40,77 s đúng câu ống nước tưới cây; pop 48,17 s đúng 'bạch tuộc không chết'; pop 64,23 s Khỉ ngạc nhiên ở câu 'Lúc nó bò… gấp đôi'; pop 74,23 s Khỉ vui ở 'Lần sau thấy bạch tuộc bò'; click 81,97 s nút theo dõi. Chữ trên màn hình vào đầu mỗi khung, khung cắt đúng đầu câu. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền theo quyết định của chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: nghỉ giữa câu 0,35 s, giữa cảnh 1,1 s, đuôi 1,0 s; trong đoạn: sau dấu chấm 0,45 s, sau câu hỏi 0,5 s. Tổng 84,5 s (2535 khung), trong khung 75–90 s. |
