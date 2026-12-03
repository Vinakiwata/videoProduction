# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** mat-troi-cua-qua-khu
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-01T11:12:25+07:00 · **Chốt:** 2026-12-01T11:12:27+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:242c569f177e` |
| `04_voice/voice_manifest.yaml` | `b1d35b50106f3736` |
| `02_design/storyboard.yaml` | `81c945188391ba3b` |
| `01_script/script.yaml` | `6206ea6100c9d2f6` |
| `00_brief/brief.yaml` | `0345d6d52eac3fc5` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 31 đoạn, 31 khung, 86 cue, 16 SFX; tổng 3576 khung = 119.2s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 43 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S06-03-a hiện 3.6 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng cue (khung) với giọng thật từng đoạn, ước vị trí từ khoá theo âm tiết trên thời lượng đo được: không cue nào vào muộn hơn từ khoá > 0,5 s. Đúng lúc: chuỗi sáng S02-02 0,63 s ('ánh sáng đi'); quỹ đạo S02-05 0,33 s; vòng sóng S02-06 0,43 s ('lực hút'); Khỉ ngạc nhiên S01-03 1,63 s trước 'hàng chục nghìn năm' (khoảng 2,0 s); vòng Mặt Trời thật S05-02 1,67 s trước 'thật ra nó đã lặn' (khoảng 2,1 s); hạt ma S04-02 0,73 s trước 'hạt ma' (khoảng 1,3 s); '170.000 năm' S03-05 2,73 s đúng lúc bắt đầu 'Đi lòng vòng'; bình luận S06-02 1,4 s và Khỉ vui 1,9 s quanh 'Bình luận cho Khỉ biết nhé' (khoảng 2,3 s); nút THEO DÕI S06-03 0,87 s. Vào sớm 0,9–1,6 s (người xem đọc trước, giọng xác nhận sau): '= 8 phút 20 giây' S02-03 1,27 s so với 'tức tám phút' khoảng 2,9 s; tia neutrino và 'xuyên qua mọi thứ' S04-03 2,0 s so với 'nhưng xuyên qua' khoảng 3,1 s; 'sâu dưới lòng núi, Ý' S04-06 2,3 s; mắt gạch chéo S05-04 1,67 s. SFX gắn đúng lượt bật của phần tử (16 SFX), không rơi vào giữa từ khoá. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 16 SFX tự tổng hợp. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,45 (giữa hai câu liền mạch, trong dải 0,25–0,5 s), breath_scene_s 0,8 (giữa cảnh), question_extra_s 0,1 (sau câu hỏi S04-01, S06-02), tail_s 1,0. Rút từ mặc định 0,6/0,9 vì video có 30 câu: bản mặc định chèn 19,1 s lặng (123,0 s), bản này 119,2 s (giọng 101,9 s) — gọn nhịp Shorts mà không dồn. Ngừng trong câu giữ nguyên theo giọng (0,40–0,58 s ở dấu phẩy/chấm). Không chỗ hẫng: khoảng lặng dài nhất 0,9 s là giữa cảnh có crossfade; không chỗ dồn: mọi câu có ≥ 0,45 s trước câu kế. |
