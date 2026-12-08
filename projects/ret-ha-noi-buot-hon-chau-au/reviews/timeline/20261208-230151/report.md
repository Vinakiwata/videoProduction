# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-08T23:01:51+07:00 · **Chốt:** 2026-12-08T23:01:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:86f368e1c467` |
| `04_voice/voice_manifest.yaml` | `6c214b2386bc9b73` |
| `02_design/storyboard.yaml` | `c4f7c1265cb21e88` |
| `01_script/script.yaml` | `b66d601e90a8e4e1` |
| `00_brief/brief.yaml` | `da9425add207d555` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 49 đoạn, 91 khung, 42 cue, 33 SFX; tổng 9155 khung = 305.167s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 109 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S08-03-a hiện 9.3 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Timeline mới: 33 SFX đều gắn enter của phần tử theo mốc khung từ giọng thật (9155 khung = 305,17 s) — whoosh 0 s, pop nhẹ đúng lúc nhãn từ khoá bật ở đầu đoạn có từ đó, pop khi Khỉ hiện ở 3 điểm nhấn, click ở nút ĐĂNG KÝ. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music rỗng). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Nhịp thở 0,45 s giữa câu, 0,8 s giữa cảnh, cộng các đoạn lặng 0,8–1,2 s cuối chương: tổng 305,2 s so với 288,1 s giọng (+6%); không khoảng lặng > 2 s ngoài nhịp chuyển chương. |
