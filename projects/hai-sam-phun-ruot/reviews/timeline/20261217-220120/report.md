# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** hai-sam-phun-ruot
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-17T22:01:20+07:00 · **Chốt:** 2026-12-17T22:01:21+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:225b6aad3809` |
| `04_voice/voice_manifest.yaml` | `103452fe2f0b46d0` |
| `02_design/storyboard.yaml` | `172fcda257d1addd` |
| `01_script/script.yaml` | `849ecb717f01165f` |
| `00_brief/brief.yaml` | `c44ba5208c85b20d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 25 đoạn, 25 khung, 29 cue, 9 SFX; tổng 2371 khung = 79.033s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 25 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | So bảng SFX (khung/30) với phụ đề: whoosh 0,00 s cùng câu móc 'phun cả ruột'; pop 7,03 s Khỉ thắc mắc ở câu 'Mất cả bộ ruột…'; whoosh 29,30 s đúng 'Ruột và nhiều cơ quan… bị đẩy ra'; pop 33,13 s Khỉ ở câu móc giữa; whoosh 34,53 s khi sợi trắng bắn ra; pop 52,83 s '6 tuần như mới'; pop 57,17 s Khỉ ở 'thở bằng hậu môn'; bubble 64,70 s khi cá chui vào; click 76,47 s nút theo dõi. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Không dùng nhạc nền theo quyết định của chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: nghỉ giữa câu 0,35 s, giữa cảnh 1,1 s, đuôi 1,0 s; trong đoạn sau dấu chấm 0,45 s, sau câu hỏi 0,5 s. Tổng 79,0 s (2371 khung), trong khoảng target 75 s ±15%; 25 cue phụ đề ngắt sau dấu câu (vd. cue 1 'Bị cua tấn công, / con hải sâm…'). |
