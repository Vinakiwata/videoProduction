# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** mau-sac-bien-mat
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-03T15:06:18+07:00 · **Chốt:** 2026-12-03T15:06:20+07:00

## Kết luận: ❌ KHÔNG ĐẠT — điểm chất lượng 84/100

8 mục: 6 đạt, 1 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## ❗ Phải sửa trước khi đi tiếp

### TML-A03 · [Chặn] Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời
- **Hiện trạng:** Phụ đề có lỗi:
- #6: hiện 0.57s < 1.0s
- #7: hiện 0.90s < 1.0s
- #9: hiện 0.70s < 1.0s
- **Cách sửa:** Xem hiện trạng, sửa sản phẩm rồi duyệt lại.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:b129507b1171` |
| `04_voice/voice_manifest.yaml` | `95121136f19a4615` |
| `02_design/storyboard.yaml` | `84fba0dc90dbca39` |
| `01_script/script.yaml` | `176cde4f4152f0c0` |
| `00_brief/brief.yaml` | `f40e514f99ec6d8f` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 29 đoạn, 29 khung, 49 cue, 7 SFX; tổng 3164 khung = 105.467s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ❌ Trượt | Phụ đề có lỗi:<br>- #6: hiện 0.57s < 1.0s<br>- #7: hiện 0.90s < 1.0s<br>- #9: hiện 0.70s < 1.0s |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S05-04-a hiện 3.7 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng cue (khung) với giọng thật từng đoạn, ước vị trí từ khoá theo âm tiết trên thời lượng đo được: không cue nào vào muộn hơn từ khoá > 0,5 s. Đúng lúc: chữ lời hứa S01-01 0,23 s, bản xám phủ dần từ 2,07 s ('sẽ nhạt dần rồi biến mất' khoảng 2,9 s, vào sớm để kịp phủ); phép thử: 'Bắt đầu' 13,03 s, 'Còn mười lăm giây' 18,0 s, 'Còn mười giây' 23,0 s, 'Còn năm giây' 28,0 s, 'Giờ chớp mắt' 33,0 s — đúng mốc 5 / 10 / 15 / 20 giây sau 'Bắt đầu', chữ đếm đổi cùng khung với lời; nhãn 'hình không đổi 1 điểm ảnh' S03-02 0,17 s, chữ 'màu mất trong đầu bạn' 0,67 s, Khỉ ngạc nhiên 1,8 s ('Màu chỉ mất trong đầu bạn' khoảng 2,1 s); chữ 'Troxler, 1804' 0,73 s (tên Troxler khoảng 1,0 s); nhãn 'sắc nét' 0,23 s, 'mờ, ở rìa' 1,33 s ('ở rìa tầm nhìn' khoảng 0,6–1,0 s, chênh 0,3 s); chữ 'biến mất' S04-09 1,07 s; màu quay lại S05-01 1,83 s ('hình trong mắt đổi chỗ, và màu quay lại' khoảng 2,3 s); Khỉ thích lắm 1,17 s; bình luận 0,93 s, Khỉ vui 1,53 s ('Bình luận cho Khỉ' khoảng 2,0 s). 7 SFX gắn đúng lượt bật: whoosh 0 s và 1 s, pop 'chớp mắt!' 33,0 s, pop Khỉ 41,3 / 96,1 / 99,43 s, click 102,4 s; từ 13,0 s tới 33,0 s (phép thử) không có SFX nào. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 7 SFX tự tổng hợp. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,4, breath_scene_s 0,8 (giữa cảnh), question_extra_s 0,1, tail_s 1,0. Tổng 105,47 s (3164 khung) trên giọng 78,1 s; lặng gồm 1 s ảnh bìa, 16 s khoảng lặng phép thử (đã chỉnh theo giọng thật để lời đếm khớp đồng hồ), nhịp thở và 1 s đuôi. Ngừng trong câu giữ nguyên theo giọng (0,28–0,6 s ở dấu phẩy/chấm/hỏi). Không chỗ hẫng ngoài phép thử: khoảng lặng dài nhất 0,8 s giữa cảnh có crossfade; không chỗ dồn. Phụ đề 36 cue đọc lại hết, đã thêm 2 cặp không ngắt (hiệu ứng, đứng yên) kèm test test_split_lines_troxler_phrases. |
