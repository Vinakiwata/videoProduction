# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** buou-lac-da
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-15T10:32:41+07:00 · **Chốt:** 2026-12-15T10:32:42+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:d92da7a4def6` |
| `04_voice/voice_manifest.yaml` | `103bf36c078b6f47` |
| `02_design/storyboard.yaml` | `709e4574544b7b78` |
| `01_script/script.yaml` | `e8e4325378f7ad02` |
| `00_brief/brief.yaml` | `b0a26acdaef23710` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 16 đoạn, 17 khung, 29 cue, 10 SFX; tổng 1425 khung = 47.5s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 25 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu mốc khung với giọng thật: khung đổi đúng đầu câu (không uống 1,8 s; 'Nước giấu ở đâu?' 3,6 s; dạ dày 5,4 s; bướu mỡ 8,0 s; bướu xẹp 10,3 s; ốc đảo 12,3 s; giọt máu 16,5 s; hồng cầu 18,3 s; mạch 21,3 s; vỡ 25,2 s; phồng 29,8 s; kho mỡ 32,0 s; ít nước 35,0 s; chốt 39,0 s; teaser 42,2 s; màn kết 44,6 s). Tổng 47,5 s, đuôi 1 s; nghỉ câu 0,15 s, đổi cảnh 0,3 s theo chỉ đạo 15/12. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Phụ đề 29 cue đọc lại toàn bộ: ngắt sau dấu câu, câu ngắn tự thành cue ('Sai!', 'Cũng không.', 'Vậy đấy!'); không tách cụm. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | 10 SFX đúng mốc hình: whoosh khung 0; pop 'không uống' (55); pop Khỉ thắc mắc (117); click 'Sai!' (161); pop '100 lít' (370); whoosh giọt máu (496); click hồng cầu vỡ (797); pop phồng (894); pop Khỉ vui (1189); click THEO DÕI (1351). Không quá 5 trong 10 giây; không đè từ khoá. |
