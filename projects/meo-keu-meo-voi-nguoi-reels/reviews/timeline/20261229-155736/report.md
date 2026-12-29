# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** meo-keu-meo-voi-nguoi-reels
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-29T15:57:36+07:00 · **Chốt:** 2026-12-29T15:57:37+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:8a1e509a4915` |
| `04_voice/voice_manifest.yaml` | `dcbfd23c6d3b4a74` |
| `02_design/storyboard.yaml` | `9d98a76590d91144` |
| `01_script/script.yaml` | `a2dc6bb9964b6b0c` |
| `00_brief/brief.yaml` | `634b17f578e5ede7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 20 đoạn, 20 khung, 23 cue, 3 SFX; tổng 2220 khung = 74.0s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 26 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | SFX và hình khớp lời: pop khung 0 cùng hai mèo đối mặt và chữ '0 tiếng meo'; pop 66,1 s khi nhãn tập sau (đàn voi) hiện; pop 71,37 s khi nút theo dõi hiện trong câu CTA. Khung đổi đúng lời theo phụ đề: mèo hoang 3,07 s 'Mèo hoang ngoài đường'; mèo nhà 5,07 s 'Vậy mà con mèo nhà bạn'; dấu hỏi 7,67 s; mèo con 11,7 s 'Mèo con mới vài tuần tuổi'; chạm mũi 18,37 s; vào nhà 24,6 s 'Trừ khi con mèo sống với người'; bóng mèo mẹ 26,27 s; tủ ăn 31,3 s; tóm lại 35,37 s; tiếng gừ 40,93 s; 50 người 45,0 s; lọc 50,0 s; hai nhà 53,83 s; chớp mắt 58,83 s; mèo đáp 62,23 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (music rỗng) theo quyết định chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Theo nhịp chuẩn của loạt: breath 0,35 s giữa câu, 1,1 s khi đổi cảnh, đuôi 1,0 s, khoảng lặng S05-04 0,6 s. Tổng 74,0 s (2220 khung), lời 64,3 s ở 4,88 âm tiết/giây; dài hơn mục tiêu vì 19 đoạn lời, giữ theo quyết định chủ dự án 28/12/2026 (độ dài do nội dung quyết định). 28 dòng phụ đề, mỗi dòng ≤ 2 dòng chữ, ngắt sau dấu phẩy/hai chấm; đã sửa ngắt 'không \| bao giờ' và 'một tiếng \| khóc'. |
