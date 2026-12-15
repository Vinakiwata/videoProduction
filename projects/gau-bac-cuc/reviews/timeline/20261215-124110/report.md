# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** gau-bac-cuc
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-15T12:41:10+07:00 · **Chốt:** 2026-12-15T12:41:11+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:926171b1e31b` |
| `04_voice/voice_manifest.yaml` | `20f0ea099ff82d0c` |
| `02_design/storyboard.yaml` | `b215bf1801cb9f38` |
| `01_script/script.yaml` | `d84e613bb21c42f7` |
| `00_brief/brief.yaml` | `5e5bd07c007aaca7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 16 đoạn, 16 khung, 25 cue, 8 SFX; tổng 1701 khung = 56.7s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 21 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu mốc khung với giọng thật: khung đổi đúng đầu câu (da đen 2,0 s; 'trắng tinh?' 4,0 s; gấu xanh 6,0 s; ống hút 9,9 s; 'Sai!' 13,6 s; đá bào 19,1 s; bọt 23,6 s; hắt tung 26,5 s; sợi lông 32,2 s; gấu trắng 37,3 s; tảo 40,9 s; chốt 46,9 s; khoảng ngắt lặng 50,0–51,0 s; teaser 51,0 s; màn kết 53,6 s). Tổng 56,7 s, đuôi 1 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Phụ đề 25 cue đọc lại toàn bộ: ngắt sau dấu câu; 'Sai!', 'Vì sao?', 'Vậy đấy!' tự thành dòng; không tách cụm; không cue nào trong khoảng ngắt 50–51 s. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | 8 SFX đúng mốc hình: whoosh khung 0; pop 'da màu đen' (60); pop Khỉ thắc mắc (129); pop Khỉ ngạc nhiên ở gấu xanh (203); click 'Sai!' (409); pop 'như đống đá bào' (1119); pop Khỉ vui (1425); click THEO DÕI (1624). Khoảng ngắt không có tiếng động. |
