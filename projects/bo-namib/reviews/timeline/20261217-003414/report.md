# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** bo-namib
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-17T00:34:14+07:00 · **Chốt:** 2026-12-17T00:34:16+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:3a8a461cf4af` |
| `04_voice/voice_manifest.yaml` | `4bbb28fea1f0e239` |
| `02_design/storyboard.yaml` | `7127f04c18727b97` |
| `01_script/script.yaml` | `a3059b6578de2436` |
| `00_brief/brief.yaml` | `1196becc8bb6a47d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 23 đoạn, 23 khung, 27 cue, 8 SFX; tổng 2647 khung = 88.233s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 32 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | So bảng sfx với phụ đề: whoosh 0,00 s cùng câu móc; pop 6,63 s là dấu hỏi + Khỉ lúc 'Vậy nước từ đâu ra?' (6,07 s); pop 18,87 s là lịch hiện ra đầu câu 'sâu trong sa mạc' (từ khoá 'một lần mỗi tháng' ở ~20,5 s, sớm ~1,6 s nhưng gắn lúc tờ lịch xuất hiện); pop 24,5 s 'biết trước sương'; pop 42,57 s 'Giọt nặng rồi'; pop 50,17 s Khỉ ngạc nhiên ngay trước 'uống hai mươi lít' (50,67 s); pop 72,83 s số 6.300 lít đúng 'Sáu trăm mét vuông'; click 85,6 s nút theo dõi. Chữ trên màn vào đầu mỗi khung, khung cắt đúng đầu câu. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (music rỗng), theo quyết định của chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: nghỉ giữa câu 0,35 s, giữa cảnh 1,1 s, đuôi 1,0 s; trong đoạn có nghỉ sau dấu chấm 0,45 s và sau câu hỏi 0,5 s. Ví dụ 12,20 → 13,30 s (sang cảnh biển) và 23,40 → 24,50 s (sang móc giữa video). Tổng 88,2 s, nằm trong 75–90 s. |
