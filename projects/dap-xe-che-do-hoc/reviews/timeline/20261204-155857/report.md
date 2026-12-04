# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** dap-xe-che-do-hoc
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-04T15:58:57+07:00 · **Chốt:** 2026-12-04T15:58:59+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:8a906ff1fdd7` |
| `04_voice/voice_manifest.yaml` | `837e6d3a11caa1ed` |
| `02_design/storyboard.yaml` | `630998dbcc1f39dc` |
| `01_script/script.yaml` | `2db70f5d247c67e5` |
| `00_brief/brief.yaml` | `9027007687afcab9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 13 đoạn, 15 khung, 42 cue, 4 SFX; tổng 1694 khung = 56.467s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 18 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S05-02-a hiện 3.9 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng cue (khung) với giọng thật từng đoạn, ước vị trí từ khoá theo âm tiết: không cue nào vào muộn hơn từ khoá > 0,5 s. Khung móc: mọi thứ hiện sẵn ở khung 0, lời vào từ 0,0 s. Đúng lúc: não bật công tắc 2,77 s cùng đầu câu 'Không phải mẹo truyền miệng'; tim và máu 6,4 s cùng 'Khi bạn đạp xe'; tế bào + giọt BDNF 11,03 s ('tiết ra BDNF' khoảng 11,8 s); nhánh nối 16,23 s ('kết nối thần kinh mới mọc ra' khoảng 16,3 s); đồng hồ 20,03 s cùng 'đi bộ nhanh hai mươi phút'; hai cột 22,43 s ('Sau đó các em tập trung' khoảng 22,6 s), nhãn 22,87/23,3 s; hai thanh 25,73 s, nhãn 'chạy nước rút' 27,13 s (khoảng 27,0 s); dòng thời gian 30,77 s, Khỉ ngạc nhiên 32,77 s ('lại giúp nhớ bài lâu hơn' khoảng 33,3 s); công thức 36,0 s cùng 'Vậy công thức là'; bạn nhỏ học 38,97 s ('thở nhanh nhưng vẫn nói được' khoảng 38,9 s), Khỉ ngầu 39,43 s; sáng/chiều 41,77 s, nhãn 42,23/42,97 s; 'mỗi người một khác' 45,17 s; bong bóng 49,3 s, chữ '20 phút' 49,63 s, Khỉ vui 50,1 s ('Bình luận hai mươi phút' khoảng 50,2 s); màn kết 52,53 s. 4 SFX gắn đúng lượt bật: whoosh 0 s, pop 32,77 / 50,1 s, click 53,27 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 4 SFX tự tổng hợp. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,4, breath_scene_s 0,8 (giữa cảnh), question_extra_s 0,1, tail_s 1,0. Tổng 56,47 s (1694 khung) trên giọng 49,0 s — sát mục tiêu 55 s (+3%). Không có ảnh bìa im lặng ở đầu: lời vào từ 0,0 s. Lặng gồm nhịp thở 0,4 s sau mỗi đoạn, 0,8 s giữa cảnh, 0,5 s sau câu hỏi S05-01, 1 s đuôi. Ngừng trong câu giữ nguyên theo giọng (0,36–0,6 s). Không chỗ hẫng: khoảng lặng dài nhất 0,8 s giữa cảnh có crossfade; không chỗ dồn. Phụ đề đọc lại hết; thêm cặp không ngắt (nhớ bài) kèm test test_split_lines_bike_phrases. |
