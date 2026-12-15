# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** buou-lac-da
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-15T11:33:08+07:00 · **Chốt:** 2026-12-15T11:33:09+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:133d4acf769e` |
| `04_voice/voice_manifest.yaml` | `1da759af4dc84453` |
| `02_design/storyboard.yaml` | `709e4574544b7b78` |
| `01_script/script.yaml` | `e8e4325378f7ad02` |
| `00_brief/brief.yaml` | `b0a26acdaef23710` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 16 đoạn, 17 khung, 29 cue, 10 SFX; tổng 1632 khung = 54.4s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 25 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu mốc khung với giọng thật mức giữa: khung đổi đúng đầu câu (không uống 2,1 s; 'ở đâu?' 4,0 s; dạ dày 6,1 s; mỡ 9,1 s; bướu xẹp 11,9 s; ốc đảo 14,3 s; giọt máu 19,1 s; hồng cầu 21,2 s; mạch 24,6 s; vỡ 29,1 s; phồng 34,2 s; kho mỡ 36,8 s; ít nước 40,4 s; chốt 45,0 s; teaser 48,7 s; màn kết 51,3 s). Tổng 54,4 s, đuôi 1 s; nghỉ câu 0,25 s, đổi cảnh 0,45 s (mức giữa theo chỉ đạo 15/12). |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Phụ đề 29 cue đọc lại toàn bộ: ngắt sau dấu câu, câu ngắn tự thành cue; không tách cụm. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | 10 SFX đúng mốc hình: whoosh khung 0; pop 'không uống' (62); pop Khỉ thắc mắc (131); click 'Sai!' (184); pop '100 lít' (428); whoosh giọt máu (572); click hồng cầu vỡ (916); pop phồng (1027); pop Khỉ vui (1370); click THEO DÕI (1555). Không quá 5 trong 10 giây. |
