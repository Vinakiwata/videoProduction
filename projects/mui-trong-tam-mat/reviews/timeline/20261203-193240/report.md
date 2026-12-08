# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** mui-trong-tam-mat
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-03T19:32:40+07:00 · **Chốt:** 2026-12-03T19:32:41+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:0dd97049e7ce` |
| `04_voice/voice_manifest.yaml` | `2ac1276c4e391333` |
| `02_design/storyboard.yaml` | `bf6324d1d09f1e4e` |
| `01_script/script.yaml` | `385b3db9d294de42` |
| `00_brief/brief.yaml` | `829adf29dd670446` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 33 đoạn, 33 khung, 80 cue, 6 SFX; tổng 3839 khung = 127.967s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 45 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S06-04-a hiện 3.7 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng cue (khung) với giọng thật từng đoạn, ước vị trí từ khoá theo âm tiết trên thời lượng đo được: không cue nào vào muộn hơn từ khoá > 0,5 s. Đúng lúc: vòng dấu hỏi S01-01 bật ở 2,67 s ('chắn ngay giữa tầm mắt' khoảng 2,5 s); hai bóng mũi S01-02 hiện ngay 5,57 s cùng 'Nó ở đó ngay lúc này'; khối mũi góc trái 12,57 s cùng 'Thấy chưa?', chữ 'khối mờ đó là mũi' 13,3 s, Khỉ ngạc nhiên 14,53 s ('chính là mũi bạn' khoảng 15,1 s); mũi đổi bên 16,57 s cùng 'Đổi mắt đi'; hai vòng góc dưới 26,1 s ('hai góc dưới' khoảng 27,4 s, vào sớm để mắt kịp nhìn); hai bóng mũi 29,57 s; ba ô 1-2-3 33,8 s; nhãn 'mắt phải thấy' 42,3 s cùng 'Mắt phải thấy', 'mắt trái thấy' 43,6 s ('mắt trái thấy' khoảng 44,0 s), chữ 'hai bóng, hai mắt' 44,3 s; vùng che 47,6 s; ghép 50,97 s; nhãn 'nhìn rõ từ đây' 62,07 s; ngón tay tách đôi 64,83 s; 'lý do 3: lạ nhất' 72,23 s; quả bóng 79,93 s cùng 'Thứ gì đúng như đoán'; mạch máu 97,5 s, nhãn 'mạch máu' 98,87 s; bóng mạch máu 101,3 s cùng 'Lúc khám mắt'; vết mờ 106,27 s cùng 'Nếu không giấu'; Khỉ thích lắm 116,83 s ở 'Khỉ đã hứa rồi mà'; bình luận 120,87 s, Khỉ vui 121,63 s. 6 SFX gắn đúng lượt bật: whoosh 0 s và 1 s, pop 14,53 / 116,83 / 121,63 s, click 124,87 s; không SFX trong hai khoảng lặng phép thử (11,07–12,57 s và 28,07–29,57 s). |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 6 SFX tự tổng hợp. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,4, breath_scene_s 0,8 (giữa cảnh), question_extra_s 0,1, tail_s 1,0. Tổng 127,97 s (3839 khung) trên giọng 114,3 s — vượt mục tiêu 120 s 6,6% (trong ±15%); lặng gồm 1 s ảnh bìa, hai khoảng 1,5 s cho phép thử, nhịp thở và 1 s đuôi. Ngừng trong câu giữ nguyên theo giọng (0,42–0,56 s ở câu hỏi, câu nhử). Không chỗ hẫng: khoảng lặng dài nhất ngoài phép thử 0,8 s giữa cảnh có crossfade; không chỗ dồn. Phụ đề 80 cue đọc lại hết; đã thêm 4 cặp không ngắt (có thể, khoa học, đeo kính, giấu đi) kèm test test_split_lines_nose_phrases. |
