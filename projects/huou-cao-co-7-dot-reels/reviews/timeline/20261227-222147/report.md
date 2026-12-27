# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** huou-cao-co-7-dot-reels
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-27T22:21:47+07:00 · **Chốt:** 2026-12-27T22:21:48+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:bfbca3085a7c` |
| `04_voice/voice_manifest.yaml` | `9b722d40655691f4` |
| `02_design/storyboard.yaml` | `421e3faecd324069` |
| `01_script/script.yaml` | `974fc5ee7461badc` |
| `00_brief/brief.yaml` | `fe80a9ae0eab5310` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 15 đoạn, 15 khung, 17 cue, 3 SFX; tổng 1810 khung = 60.333s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 22 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | SFX và hình khớp lời: pop khung 0 cùng hươu và chữ '7 đốt, bằng cổ bạn?'; pop 54,23 s khi nhãn 'Tập sau: mèo kêu meo' hiện; pop 57,70 s khi nút theo dõi hiện trong câu CTA. Khung đổi đúng lời theo phụ đề: câu hỏi 4,37 s 'Vậy cổ dài nhờ đâu?'; cổ người 9,03 s 'Cổ bạn có bảy đốt'; thước kẻ 11,97 s 'Cổ hươu cũng bảy đốt'; hai hàng 16,33 s 'Không thêm đốt nào'; hàng thú 19,60 s 'Từ con chuột tới cá voi'; gen 25,43 s; khoá 29,37 s 'Ở người'; đốt thứ 8 35,63 s 'Lạ hơn nữa'; tầm với 39,57 s 'Nhờ vậy'; uống nước 44,63 s 'Dù vậy'; sờ gáy 49,83 s; tập sau 54,23 s; kết 57,30 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (music rỗng) theo quyết định chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Theo nhịp chuẩn của loạt: breath 0,35 s giữa câu, 1,1 s khi đổi cảnh, 0 s trước khoảng lặng S05-02 0,6 s, đuôi 1,0 s. Tổng 60,33 s (1810 khung, bản Reels), +1% so với mục tiêu 60 s, dưới giới hạn Shorts. Phụ đề 22 cue ngắt theo cụm (bộ tách dòng sửa 27/12: vế mở ngắn gộp vào vế sau, không để 'như', 'thứ' cuối dòng), vd. 'Ở người, số đốt cổ mà lệch đi \| thường kéo theo nhiều bệnh nặng khác.' |
