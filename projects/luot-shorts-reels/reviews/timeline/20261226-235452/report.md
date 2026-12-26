# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** luot-shorts-reels
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-26T23:54:52+07:00 · **Chốt:** 2026-12-26T23:54:53+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:8fc2cdf8f145` |
| `04_voice/voice_manifest.yaml` | `0a1456a988568d68` |
| `02_design/storyboard.yaml` | `fe4e121368de57a6` |
| `01_script/script.yaml` | `54de4045b8d020e4` |
| `00_brief/brief.yaml` | `8dab83af28c04e4b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 16 đoạn, 18 khung, 24 cue, 4 SFX; tổng 2012 khung = 67.067s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 26 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | SFX và hình khớp lời: whoosh khung 0 cùng khung móc (đồng hồ, điện thoại); click 7,77 s khi nhãn 'mổ nút, có hạt' hiện, đúng 'cho chim mổ nút để nhận hạt'; pop 60,97 s khi nhãn tập sau hiện; pop 64,43 s khi nút THEO DÕI hiện trong câu CTA. Khung đổi đúng lời theo phụ đề: hai hộp A/B 2,87 s 'Vì sao lướt mãi…'; mổ nút 7,77 s; chim A 11,67 s 'Chim A:'; chim B 16,03 s 'Chim B:'; hết hạt 20,43 s 'Thôi không cho hạt nữa'; vuốt = mổ 'Lướt video cũng vậy'; video chán/hay và 'video hay ở đâu' chia giữa S03-02; não im/sáng chia đúng 'Lúc ấy dopamine bùng lên'; bảng tin 'Còn bảng tin…'; bạn = chim B 'Tóm lại'; điểm dừng 'Vậy hãy tự tạo điểm dừng'; hai thanh 'Trong một thử nghiệm…'. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (music rỗng) theo quyết định chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Theo nhịp chuẩn của loạt (giống video Bạc hà 67,4 s): breath 0,35 s giữa câu, 1,1 s khi đổi cảnh, 0 s trước khoảng lặng S05-02 0,6 s, đuôi 1,0 s. Tổng 67,07 s (2012 khung, bản Reels câu cuối ngắn hơn), +12% so với mục tiêu 60 s (trong ±15%), dưới giới hạn Shorts 3 phút. |
