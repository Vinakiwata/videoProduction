# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** internet-duoi-day-bien
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-09T20:39:13+07:00 · **Chốt:** 2026-12-09T20:39:15+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:0f2d1a16d4d6` |
| `04_voice/voice_manifest.yaml` | `b2f5a33142804fe3` |
| `02_design/storyboard.yaml` | `cd853ff77caf1c58` |
| `01_script/script.yaml` | `a90bd80722946345` |
| `00_brief/brief.yaml` | `200cfba3a77628b6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 12 đoạn, 12 khung, 21 cue, 5 SFX; tổng 1157 khung = 38.567s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 13 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng khung hình với giọng thật từng đoạn: không khung nào vào muộn hơn từ khoá > 0,5 s. Khung móc: cáp đáy biển, chữ móc và nhãn loạt hiện sẵn ở khung 0, lời vào từ đầu (0–1,8 s). Cận gửi ảnh 2,0 s cùng câu 2; Khỉ ngạc nhiên 3,6 s cùng 'lặn qua đáy biển'; hai bờ nối cáp 5,6 s cùng '99%'; vườn ống nước 9,1 s; mặt cắt cáp 12,0 s; móc giữa bài cáp đứt 14,9 s; năm tuyến 2023 17,5 s (trả lời móc); mạng chậm 22,3 s; tàu sửa 26,0 s; lời mời 28,7 s; gấu nước 32,3 s; màn kết 35,4 s. 5 SFX đúng mốc phần tử. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Không dùng nhạc nền (music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 5 SFX tự tổng hợp (whoosh, 3 pop, click). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,15, breath_scene_s 0,4, question_extra 0, tail_s 1,0: tổng 38,57 s (1157 khung) trên giọng 35,3 s, trong khung 35–42 s. Đọc phụ đề: 21 cue, ngắt sau dấu câu; cue năm 2023 tách 'Đầu năm hai nghìn không trăm hai mươi ba, / cả năm tuyến…' đúng chỗ phẩy, không mồ côi số. Chủ dự án nghe nhịp ở bản cuối. |
