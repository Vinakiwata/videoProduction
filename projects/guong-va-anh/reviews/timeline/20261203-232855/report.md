# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** guong-va-anh
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-03T23:28:55+07:00 · **Chốt:** 2026-12-03T23:28:56+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:f98ab70c692c` |
| `04_voice/voice_manifest.yaml` | `3584eb9356a1e366` |
| `02_design/storyboard.yaml` | `b4cf25d4c9673f39` |
| `01_script/script.yaml` | `6ef77a96877c616c` |
| `00_brief/brief.yaml` | `606db56dca7a7e1a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 25 đoạn, 35 khung, 91 cue, 6 SFX; tổng 3665 khung = 122.167s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 43 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S06-03-a hiện 3.7 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng cue (khung) với giọng thật từng đoạn, ước vị trí từ khoá theo âm tiết trên thời lượng đo được: không cue nào vào muộn hơn từ khoá > 0,5 s. Đúng lúc: cắt sang tấm ảnh 3,37 s ('Nhưng nhìn tấm ảnh' khoảng 3,3 s); '3 lý do!' 9,13 s ('Có ba lý do' khoảng 9,0 s); mũi tên lật 12,37 s cùng 'gương lật trái phải'; nhãn 'tay phải' 15,0 s, 'tay trái?' 16,17 s ('giơ tay trái' khoảng 17,3 s, vào sớm để mắt kịp nhìn); trục và hai nửa mặt 20,1 s ('Nhưng không ai…' khoảng 20,6 s); bốn vòng khoanh 23,43 s cùng 'Ngôi tóc, nốt ruồi'; cắt sang mặt lật 26,13 s ('tất cả đều đổi bên' khoảng 27,2 s — hình đi trước lời 1 s để người xem kịp thấy vòng nhảy bên); mắt/máy ảnh 29,73 s; trái tim 35,83 s cùng 'não thích'; lịch 37,6 s ('Bạn soi gương mỗi ngày' khoảng 37,5 s); nhãn 'ảnh thật' 44,0 s, 'ảnh lật' 45,33 s; dấu chọn 48,0 s, Khỉ ngạc nhiên 49,37 s ('Còn bạn bè của họ lại chọn tấm thật' khoảng 49,0 s); nhãn '30 cm' 58,4 s; tia 60,53 s ('Phần nào gần ống kính' khoảng 60,4 s); thước đo chân mũi 67,67 s ('chân mũi trông rộng hơn' khoảng 67,4 s); ảnh lưu bị lật 79,43 s ('nhưng bấm chụp xong' khoảng 79,1 s); nhãn dãy mặt 92,7 / 93,73 / 94,77 s; vòng chọn bản đẹp 98,0 s, Khỉ thích lắm 99,87 s ('Não lặng lẽ tô đẹp' khoảng 99,7 s); ba bạn 104,77 s ('Bạn chỉ đang nhìn mình…' khoảng 104,9 s); bình luận 115,33 s, Khỉ vui 116,0 s; màn kết 118,2 s. 6 SFX gắn đúng lượt bật: whoosh 0 s và 1 s, pop 49,37 / 67,67 / 116,0 s, click 119,1 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 6 SFX tự tổng hợp. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,4, breath_scene_s 0,8 (giữa cảnh), question_extra_s 0,1, tail_s 1,0. Tổng 122,17 s (3665 khung) trên giọng 109,9 s — vượt mục tiêu 110 s 11% (trong ±15%); lặng gồm 1 s ảnh bìa, nhịp thở 0,4 s sau mỗi đoạn, 0,8 s giữa cảnh, 0,5 s sau câu hỏi S03-01 và S06-02, 1 s đuôi. Ngừng trong câu giữ nguyên theo giọng (0,48–0,54 s). Không chỗ hẫng: khoảng lặng dài nhất 0,8 s giữa cảnh có crossfade; không chỗ dồn. Phụ đề đọc lại hết; đã thêm 5 cặp không ngắt (đối xứng, quen thuộc, xem trước, tính được, người khác) kèm test test_split_lines_mirror_phrases. |
