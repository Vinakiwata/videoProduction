# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** dua-an-luoi
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-16T21:57:32+07:00 · **Chốt:** 2026-12-16T21:57:33+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:c3371be0951f` |
| `04_voice/voice_manifest.yaml` | `6b655cbb77cc8753` |
| `02_design/storyboard.yaml` | `1afc91fc696d8e6d` |
| `01_script/script.yaml` | `4b2d08346a69fe7a` |
| `00_brief/brief.yaml` | `0b97e7a05ec6ee7b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 22 đoạn, 22 khung, 33 cue, 8 SFX; tổng 2644 khung = 88.133s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 30 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với giọng thật (2644 khung = 88,1 s @30 fps, 22 khung hình, 33 cue). Không cue nào vào muộn quá 0,5 s so với từ khoá: 0 s khung 0 dứa cắn + kéo nhảy + whoosh, lời ngay khung 0; 2,5 s hai bát thạch + pop; 6,6 s câu hỏi 'cùng là dứa?' (pop Khỉ 7,4 s); 11,2 s dạ dày (lời hứa); 15,6 s kéo cắt đạm (câu trả lời đầu tiên); 19,6 s thạch mất khung; 23,2 s lớp nhầy + click; 27,6 s kim; 31,4 s nồi đun; 35,2 s bát đông; 38,3 s nướng dứa + pop; 42,3 s 'vì sao mang kéo?' (pop Khỉ 43,0 s); 45,8 s sâu; 49,8 s ướp thịt; 54,0 s thịt nhão; 59,2 s kéo trong dạ dày; 64,6 s khiên nhầy + pop; 69,5 s lưỡi tự lành; 74,8 s dứa ăn bạn thật; 79,3–80,3 s khoảng ngắt 1 s; 80,3 s chuối; 84,9 s màn kết, click 85,5 s. Phụ đề khớp lời. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo luật 16/12: breath 0,35 s giữa đoạn, 1,1 s khi chuyển vấn đề, đuôi 1,0 s. Câu hỏi chính 6,6 s, lời hứa 11,2 s, câu trả lời đầu tiên 15,6 s (trước giây 20); câu hỏi giữa video 42,3 s; góc dạ dày 59,2 s; ngắt 1 s trước câu nối. Tổng 88,1 s, trong khung 75–90 s. |
