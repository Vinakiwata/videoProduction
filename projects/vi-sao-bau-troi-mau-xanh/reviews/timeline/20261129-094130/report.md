# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** vi-sao-bau-troi-mau-xanh
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-11-29T09:41:30+07:00 · **Chốt:** 2026-11-29T09:43:47+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:c729d5f16f1c` |
| `04_voice/voice_manifest.yaml` | `2ba1445bb25c838a` |
| `02_design/storyboard.yaml` | `63f545964761851b` |
| `01_script/script.yaml` | `50cbbbc4408e90a9` |
| `00_brief/brief.yaml` | `e26343beb491ebb8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 14 đoạn, 16 khung, 58 cue, 7 SFX; tổng 1642 khung = 54.733s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 18 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S05-02-a hiện 3.9 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với nhịp lời đo bằng voice_pauses. Không cue nào vào muộn quá 0,5 giây so với từ khoá. Dấu hỏi S01-01-a e5 vào 3.63s, ngay sau 'trắng… xanh' (lặng 3.83s), trước câu hỏi. Lăng kính và whoosh vào 6.27s, đúng đầu 'Thật ra'. Nhãn 'tán xạ' vào 19.53s, trước nhịp 'Hiện tượng này gọi là tán xạ' (lặng 19.63s). Tia đỏ đi thẳng S03-03-b e4 vào 24.57s, trước 'còn ánh đỏ' (lặng 25.17s). Khỉ và chữ 'Bầu trời xanh!' cùng pop vào 28.9s, đúng 'Vì thế' (lặng 28.97s). Mắt S04-01 e4/e5 vào 34.23s, trước 'và mắt ta' (lặng 34.77s). Tia hoàng hôn và whoosh vào 38.1s, đúng 'ánh nắng đi xiên' (lặng 38.10s). Icon hoàng hôn vào 48.43s, trước 'còn hoàng hôn' (lặng 48.77s). Nút đăng ký và click vào 51.63s, giữa lời CTA. Có 7 SFX trong 54,7 giây, không cái nào đè từ khoá. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | timeline.yaml có music: [] — kênh không dùng nhạc nền (chủ dự án chốt 'Không dùng nhạc' ở Tool 09), nên không có ducking, nguồn hay giấy phép để kiểm. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | breath_s: giữa hai câu liền mạch 0,6s (S02-01, S03-01..03, S04-01, S04-02, S05-01). Sau câu hỏi móc S01-01 là 1,0s. Sau hai ý lớn S02-02 (bước sóng) và S04-03 (hoàng hôn) là 0,9s. S03-04 có breath 0 nhưng nối đoạn lặng S03-05 0,8s (30.60→31.40s) để hình đáp án diễn. Đuôi sau CTA 1,0s. Trong câu, phụ đề cắt đúng nhịp ngắt thật: 2.367, 8.333, 23.533, 33.000, 38.133, 47.800s đều trùng voice_pauses. Không có chỗ dồn (<0,25s) hay hẫng (>1,0s). |
