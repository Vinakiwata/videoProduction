# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-11-29T12:54:42+07:00 · **Chốt:** 2026-11-29T12:54:43+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:ec8d9ed5324e` |
| `04_voice/voice_manifest.yaml` | `90a077b18fff94b3` |
| `02_design/storyboard.yaml` | `ff45930f3bb26c44` |
| `01_script/script.yaml` | `1bc75f074e2148a0` |
| `00_brief/brief.yaml` | `c83cdc1920bbd95e` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 14 đoạn, 15 khung, 48 cue, 7 SFX; tổng 1721 khung = 57.367s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 19 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S05-03-a hiện 3.7 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với nhịp lời đo bằng voice_pauses. Không cue nào vào muộn quá 0,5 giây so với từ khoá. - 2,93 s: số '400 tấn' + pop, câu 1 kết thúc ở 3,53 s; 'bốn trăm tấn' ≈ 2,9–3,5 s. - 3,83 s: máy bay ngóc mũi, đầu 'Vậy mà nó vẫn bay lên được'. - 5,30 s: Khỉ thắc mắc, ngay sau lặng 5,20 s, đúng 'Vì sao vậy?'. - 12,37 s: dòng khí + whoosh, ngay trước 'cánh bẻ' (lặng 12,73 s sau 'lao nhanh,'); mũi tên khí xuống 13,53 s ≈ 'đi xuống'. - 16,97 s: mũi tên lực nâng + pop, trước 'đẩy ngược cánh lên' (lặng 17,07 s). - 22,30 s: 'áp suất thấp', trước 'áp suất thấp hơn' (lặng 22,53 s); 'áp suất cao' 23,23 s ≈ 'phía dưới cánh'. - 27,37 s: lực nâng mọc lại, trước 'cùng một lực nâng' (lặng 27,53 s). - 30,70 s: cột 4X và 'tốc độ x2', đúng 'Nhanh gấp đôi' (lặng 30,73 s). - 35,50 s: 'gần 300 km/h' ≈ 'ba trăm'. - 39,60 s: ô tạ + '1 m² gánh 700 kg', trước 'mỗi mét vuông gánh' (lặng 39,83 s). - 44,10 s: Khỉ ngạc nhiên, ngay sau 'Còn động cơ?' (lặng 44,03 s); mũi tên đẩy 45,40 s, trước 'mà đẩy nó lao tới' (lặng 45,47 s). - 51,20 s: Khỉ vui + pop ≈ 'nhấc bổng'. - 54,40 s: nút + click, giữa lời CTA. Có 7 SFX trong 57,4 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | timeline.yaml có music: []. Kênh không dùng nhạc nền (chủ dự án chốt 'Không dùng nhạc' ở Tool 09), nên không có ducking, nguồn hay giấy phép để kiểm. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | breath_s: giữa câu liền mạch 0,6 s (S02-01, S02-02, S03-01, S04-01, S04-02, S05-01); sau câu hỏi móc S01-01 1,0 s; sau hai ý lớn S02-03 (lực nâng) và S04-03 (diện tích cánh) 0,9 s; S05-02 0,7 s trước CTA. S03-02 breath 0 nối đoạn lặng S03-03 0,6 s (28,40→29,00 s) để hình lực nâng ngấm. Đuôi sau CTA 1,0 s. Phụ đề trong đoạn cắt đúng nhịp ngừng thật: 3,533 / 8,400 / 16,133 / 22,533 / 45,467 / 50,567 s trùng voice_pauses (đã sửa thuật toán: cụm kết bằng dấu câu tìm lặng thật trong ±0,8 s; không ngắt giữa 'ki lô mét', 'ba trăm', 'so với'). Tổng 57,37 s ≤ 60 s. |
