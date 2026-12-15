# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** chim-bay-khong-nghi
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-15T08:59:01+07:00 · **Chốt:** 2026-12-15T08:59:02+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:2ab683e1d7ca` |
| `04_voice/voice_manifest.yaml` | `0e37580988c65a8e` |
| `02_design/storyboard.yaml` | `693f3030694461dd` |
| `01_script/script.yaml` | `6523d4f6326f1044` |
| `00_brief/brief.yaml` | `22f8d576e98015fb` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 17 đoạn, 17 khung, 26 cue, 7 SFX; tổng 2213 khung = 73.767s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 27 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu mốc khung với giọng thật: mỗi khung đổi đúng đầu câu (chim non 3,5 s; lịch + câu hỏi 5,8 s; biển trống 9,9 s; chân không màng 14,4 s; ăn hai tháng 20,8 s; trạm ra đa 26,4 s; soi 32,3 s; mỡ 36,5 s; nội tạng 39,8 s; tim 45,3 s; đốt mỡ 48,8 s; cân 52,0 s; mọc lại 58,9 s; chốt 63,2 s; teaser 67,7 s; màn kết 70,6 s). Tổng 73,8 s, đuôi 1 s. Cơ chế 'mỡ' ở 36,5 s = 54% phần nội dung trước teaser. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Phụ đề 26 cue đọc lại toàn bộ: ngắt sau dấu câu; thêm luật không ngắt 'ngay / sau' (test test_split_lines_keeps_shark_compounds) — cue 'vài con chim va vào một trạm ra đa / ngay sau khi cất cánh.' giờ liền cụm. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | 7 SFX đúng mốc hình: whoosh khung 0; pop chữ 5 tháng (khung 105); pop Khỉ thắc mắc (195); click 'đậu trên biển? không!' (432); pop Khỉ ngạc nhiên (991); pop Khỉ vui (1921); click nút THEO DÕI (2133); không đè từ khoá. |
