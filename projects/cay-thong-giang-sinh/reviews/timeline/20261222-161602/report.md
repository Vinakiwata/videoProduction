# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-22T16:16:02+07:00 · **Chốt:** 2026-12-22T16:16:03+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:9b18d2fd1bfd` |
| `04_voice/voice_manifest.yaml` | `efd2707c56b01a9a` |
| `02_design/storyboard.yaml` | `2d46c68aa4deb1b4` |
| `01_script/script.yaml` | `306e8bf0eac05f48` |
| `00_brief/brief.yaml` | `74aebe8c559abd91` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 15 đoạn, 17 khung, 27 cue, 4 SFX; tổng 2060 khung = 68.667s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 26 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu sfx và phụ đề: whoosh khung 0 (0,00 s) cùng lúc cây thông và câu hỏi mở đầu; click khung 827 (27,57 s) khi nhãn 'Strasbourg, 1539' vào, ngay trước cue 11 'năm 1539' (27,57–29,90 s); pop khung 1620 (54,00 s) khi trang báo hiện, trùng đầu cue 21 'đăng trên báo London Illustrated News'; pop khung 1945 (64,83 s) khi nút THEO DÕI hiện, trong cue 25 'Theo dõi Khỉ Khám Phá'. Nhãn 'Ai Cập, Trung Quốc, Do Thái' vào ở 0,2 khung S02-02, trong cue 4 nói đúng ba tên đó. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | music rỗng trong timeline.yaml: video không dùng nhạc nền theo quyết định của chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath 0,3 s giữa câu liền mạch, 0,6 s khi đổi cảnh, đuôi 1,0 s. breath_s từng đoạn: S01-01 0,6 (sau câu hỏi mở đầu), S02-01 0,3, S03-02 0,6, S04-02 0,6, S05-02 0 vì có khoảng lặng S05-03 0,8 s ngay sau, S07-01 0 vì có S07-02 0,8 s. Không có khoảng nghỉ dưới 0,25 s giữa hai câu hay trên 1,1 s. Tổng 68,7 s (sau khi đổi lượt S05-01). |
