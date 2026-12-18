# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** ech-nuot-bang-mat
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-18T07:44:39+07:00 · **Chốt:** 2026-12-18T07:44:40+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:0202f0552e8f` |
| `04_voice/voice_manifest.yaml` | `67d7a56575af32b6` |
| `02_design/storyboard.yaml` | `bcd7a6123c18ee3e` |
| `01_script/script.yaml` | `288609432a74fad6` |
| `00_brief/brief.yaml` | `8f6a343f319079ff` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 22 đoạn, 22 khung, 26 cue, 6 SFX; tổng 2151 khung = 71.7s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 26 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | So bảng SFX (khung/30) với phụ đề: pop 0,00 s cùng câu móc và mắt ếch tụt; pop 5,83 s Khỉ thắc mắc ở 'Nhắm mắt cho ngon miệng à?'; pop 40,83 s Khỉ ngạc nhiên ở câu móc giữa; pop 52,73 s kết quả 'nuốt gần gấp đôi'; pop 57,40 s Khỉ vui ở 'ăn bằng mắt là nghĩa đen'; click 69,13 s nút theo dõi. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Không dùng nhạc nền theo quyết định của chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: nghỉ giữa câu 0,35 s, giữa cảnh 1,1 s, đuôi 1,0 s; trong đoạn sau dấu chấm 0,45 s, sau câu hỏi 0,5 s. Tổng 71,7 s (2151 khung), trong khoảng target 70 s ±15%; 26 cue phụ đề ngắt sau dấu câu. |
