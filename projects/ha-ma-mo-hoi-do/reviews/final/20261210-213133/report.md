# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** ha-ma-mo-hoi-do
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-10T21:31:33+07:00 · **Chốt:** 2026-12-10T21:31:47+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:d10530d7606d` |
| `09_mix/manifest.json` | `e63c2c24bb3dbc4f` |
| `01_script/script.yaml` | `95d4cee163a84e81` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.5 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 68.567s, tiếng 68.566s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 17 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.6 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: phụ đề master trùng từng chữ với script.yaml (279/279 từ, FIN-A08 đạt). Lời vào từ 0,04 s. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết contact.png: móc 'mồ hôi đỏ như máu!' trên hà mã đổ giọt đỏ ngay khung 0, cận mặt giọt mồ hôi ở 2,2 s (bằng chứng hình) → hai bí ẩn: da trần dưới nắng (5,8–15,6 s), vết thương ít nhiễm trùng (15,6–21,6 s) → 'vì sao?' 21,6 s → manh mối: lau gạc, trong suốt → đỏ → nâu, 2 chất màu (25,4–37,3 s) → 'giải cả 2 bí ẩn!' 37,3 s → lời giải: kem chống nắng, kháng sinh bôi sẵn, vết thương ít nhiễm trùng (40,0–52,9 s) → câu chốt vòng về móc 'lớp áo bảo vệ' (52,9 s) → mời bình luận, teaser cá 400 tuổi, theo dõi. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity: đoạn tĩnh dài nhất 3,6 s (FIN-A09 đạt). Lần dựng trước 5,6 s ở S02-02 và 4,7 s ở S04-04 → tăng chuyển động A-NANG và A-HM-AO ở 06, dựng lại 07–10. freezedetect d=3: không đoạn nào. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png 400 px: mọi chữ trên tấm nền đọc rõ ('mồ hôi đỏ như máu!', 'Động vật kỳ lạ #6', 'bí ẩn 1: không cháy nắng?', 'bí ẩn 2: vết thương', 'vì sao?', 'lau bằng gạc', 'trong suốt, đỏ, rồi nâu', '2 chất màu', 'giải cả 2 bí ẩn!', 'màu đỏ là kem chống nắng', 'kháng sinh bôi sẵn', 'vết thương ít nhiễm trùng', 'lớp áo bảo vệ', 'bạn chọn màu gì?', 'tập sau: cá 400 tuổi', 'THEO DÕI'). Nhỏ nhất bong bóng 'màu tím!' vẫn đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án bỏ từ 08/12/2026 (kênh không còn brand.ai_disclosure); chủ dự án tự gắn nhãn AI trên nền tảng. Khung cuối 68,5 s có logo, lời cảm ơn, nút THEO DÕI. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 89/100.<br>- Nội dung 19/20: 5 nguồn (Nature 2004 Saikawa, Nature News, Scientific American, Science News); cấu trúc bí ẩn → manh mối → một lời giải cho cả hai; giữ độ chắc ('có thể là lý do'). Trừ 1: tác dụng kháng khuẩn mới đo trong phòng thí nghiệm.<br>- Hình ảnh 18/20: hà mã theo bản chủ dự án duyệt, 12 cảnh + 5 sơ đồ, không quá 2 sơ đồ liền nhau, Khỉ 3 lần. Trừ 2: sơ đồ UV và đĩa vi khuẩn còn đơn giản.<br>- Âm thanh 18/20: −14,0 LUFS, SFX thấp hơn giọng ≥ 17 dB, cao độ trải 1,42 nửa cung. Trừ 2: chưa có người nghe trực tiếp.<br>- Nhịp độ 18/20: 68,6 s; bằng chứng hình ở 2,2 s; móc câu hỏi ở 21,6 / 37,3 s; đổi hình ~4 s. Trừ 2: đoạn bí ẩn 1 dài 9,8 s một hình.<br>- Hoàn thiện 16/20: phụ đề khớp 279/279, màn kết đủ. Trừ 4: phụ đề còn ngắt 'lớp kem / chống nắng'; dài hơn mục tiêu 60 s khoảng 8 s.<br>Ba việc nên cải thiện: (1) thêm ('kem','chống') vào bộ không ngắt; (2) chia khung bí ẩn 1 thành hai hình; (3) gọt lời để sát 60 s. |
