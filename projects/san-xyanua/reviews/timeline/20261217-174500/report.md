# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** san-xyanua
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-17T17:45:00+07:00 · **Chốt:** 2026-12-17T17:45:02+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:7f08d233ab42` |
| `04_voice/voice_manifest.yaml` | `5eaced1b181a60fd` |
| `02_design/storyboard.yaml` | `a33a7320806444a6` |
| `01_script/script.yaml` | `6fbcf2ade03aa6a6` |
| `00_brief/brief.yaml` | `9fd66058657dc6c8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 21 đoạn, 21 khung, 25 cue, 7 SFX; tổng 2139 khung = 71.3s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 22 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | So bảng SFX với phụ đề: whoosh 0,00 s cùng câu móc; pop 7,83 s Khỉ thắc mắc trong câu 'Vậy sao bao đời…' (7,37 s); pop 14,27 s đúng 'Nhìn vào một tế bào sắn'; pop 28,33 s đúng 'Men gặp linamarin'; pop 43,50 s Khỉ vui trong 'Bước ba: luộc… mở vung' (42,87 s); pop 47,67 s Khỉ ngạc nhiên trong 'Lạ hơn: lá sắn…' (47,10 s); click 68,73 s nút theo dõi. Chữ trên màn hình vào đầu mỗi khung, khung cắt đúng đầu câu. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền theo quyết định của chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: nghỉ giữa câu 0,35 s, giữa cảnh 1,1 s, đuôi 1,0 s; trong đoạn: sau dấu chấm 0,45 s, sau câu hỏi 0,5 s. Tổng 71,3 s (2139 khung), trong khoảng target 70 s ±15%. |
