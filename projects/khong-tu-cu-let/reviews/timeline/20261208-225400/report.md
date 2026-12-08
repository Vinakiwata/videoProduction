# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** khong-tu-cu-let
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-08T22:54:00+07:00 · **Chốt:** 2026-12-08T22:54:01+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:86014a0c8a2c` |
| `04_voice/voice_manifest.yaml` | `078c90b462c84a98` |
| `02_design/storyboard.yaml` | `324087c1607d831d` |
| `01_script/script.yaml` | `6eb7e7e750453b28` |
| `00_brief/brief.yaml` | `71f17b0edbd28ef5` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 11 đoạn, 13 khung, 23 cue, 4 SFX; tổng 1208 khung = 40.267s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 13 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng khung hình với giọng thật từng đoạn: không khung nào vào muộn hơn từ khoá > 0,5 s. Khung móc: cận bàn tay + lông vũ, chữ móc và nhãn loạt hiện sẵn ở khung 0, lời vào từ đầu (0–1,56 s). 'thử ngay' 1,97 s cùng câu 2; Khỉ ngạc nhiên 3,67 s ('chẳng thấy nhột'); 'tiểu não đoán trước' 5,83 s, hình não 7,70 s; tín hiệu nhẹ đi 10,0 s; người khác cù 14,13 s; móc giữa bài 'rô bốt cù thì sao?' 17,90 s; trả lời 'chậm 0,2 giây' 21,13 s; não lọc bớt 24,90 s; câu hỏi 29,97 s; tập sau 33,60 s; màn kết 36,33 s. Phụ đề 23 cue ngắt sau dấu câu. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Không dùng nhạc nền (music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 4 SFX tự tổng hợp (whoosh, 2 pop, click). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,4, breath_scene_s 0,8, tail_s 1,0. Tổng 40,27 s (1208 khung) trên giọng 34,0 s — trong khung 35–42 s (luật mới sau đường cong đạp xe). Lời vào từ khung 0. Lặng: 0,4 s sau mỗi đoạn, 0,8 s giữa cảnh, 1 s đuôi. |
