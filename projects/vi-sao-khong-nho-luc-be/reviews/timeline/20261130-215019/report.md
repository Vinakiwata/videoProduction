# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** vi-sao-khong-nho-luc-be
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-11-30T21:50:19+07:00 · **Chốt:** 2026-11-30T21:50:21+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:21f06a689301` |
| `04_voice/voice_manifest.yaml` | `552135c02870a984` |
| `02_design/storyboard.yaml` | `c2e08912a6e88a4f` |
| `01_script/script.yaml` | `ec4526961112f2f1` |
| `00_brief/brief.yaml` | `b58c62611a9ac54c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 25 đoạn, 25 khung, 75 cue, 15 SFX; tổng 3373 khung = 112.433s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 39 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S06-03-a hiện 3.7 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với giọng thật (đầu đoạn trong timeline, mốc phụ đề ngắt theo lặng thật). Không cue nào vào muộn quá 0,5 giây so với từ khoá:<br>- 0 s ảnh bìa + whoosh; 1,00 s lời bắt đầu, lịch bật 1,13 s trong cue 'Hơn một nghìn ngày đầu đời'.<br>- 4,2 s khung ký ức trắng; 8,0 s não khoá; Khỉ ngạc nhiên 10,63 s trong cue 'Sai rồi. Và ký ức ấy có thể vẫn còn'.<br>- 13,67 s thí nghiệm đồ chơi treo nôi; lịch 7 ngày 18,03 s đúng 'Một tuần sau'.<br>- 22,93 s phòng chụp não; 26,73 s não + ảnh lạ 27,33 s đúng 'Bé xem ảnh lạ'; dòng 'từ 1 tuổi' 31,13 s cuối câu 'càng nhận ra ảnh ấy', nối sang 'Rõ nhất từ khoảng một tuổi' 32,43 s.<br>- 34,67 s phòng khách 'Memory, 2014'; 38,93 s biểu đồ, '8–9 tuổi: dưới 40%' 41,77 s trong cue 'Đến tám, chín tuổi'; 44,7 s trục thời gian 7 tuổi.<br>- 49,67 s tế bào mới; 54,87 s chuột + mạch, 'tế bào mới: ký ức mờ đi' 56,93 s đúng cue 'tế bào mới chen vào mạch cũ làm ký ức mờ đi'; 60,63 s thư viện.<br>- 63,67 s góc chơi, bong bóng từ 66,73 s trong cue 'một năm sau vốn từ đã nhiều hơn hẳn'; 69,4 s bong bóng từ cũ; 72,97 s sách không tên.<br>- 77,7 s chuột + ánh sáng, 'chiếu sáng: ký ức quay lại' 79,3 s đúng cue 'chiếu ánh sáng vào nhóm tế bào…'.<br>- 83,07 s đám đông; dòng 'gần 40%' 85,7 s — sớm khoảng 1,5 s so với lời 'gần bốn mươi phần trăm' (đã ghi nhận, cần đủ thời gian đọc 7 từ); 89,97 s ký ức ghép; 94,13 s 'rồi sao nữa?'.<br>- 100,1 s câu chốt, Khỉ thích lắm 101,3 s; 104,1 s bình luận, Khỉ vui 106,13 s trong cue 'Bình luận cho Khỉ biết nhé!'; 108,47 s màn kết + CTA. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh): không có gì cần giảm âm hay ghi giấy phép. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | breath_s: giữa câu liền mạch 0,6 s; 0,9 s sau các ý lớn S01-03 (lời hứa), S02-05 (em bé có nhớ), S03-03 (phai quanh 7 tuổi), S04-07 (ký ức quay lại), S05-03 (mẹo); 0,7 s trước câu kêu gọi; đuôi sau CTA 1,0 s. Phụ đề 39 cue (73 cue hình), cắt đúng nhịp ngừng thật. Không ngắt giữa cụm: thêm vào luật 'khoảnh khắc', 'tế bào thần kinh', 'sách không tên', 'nhiều chi tiết', số + 'em bé' (test mới test_split_lines_baby_memory_phrases, 22 test timeline xanh). 15 SFX. Tổng 112,4 s (3373 khung @ 30 fps) — giọng 96,1 s + nhịp thở + ảnh bìa + đuôi; dưới giới hạn 180 s, trong ±15% đích 100 s của brief. |
