# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** ot-cay-ao-giac
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-15T21:55:34+07:00 · **Chốt:** 2026-12-15T21:55:49+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:577d1dda973e` |
| `09_mix/manifest.json` | `f38ced863b2af946` |
| `01_script/script.yaml` | `157ed4e9eea00c50` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.5 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 71.833s, tiếng 71.833s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 18 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.1 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 18/18 đoạn giọng; phụ đề master trùng từng chữ với script.yaml (300/300 từ). Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (19 khung hình + khung cuối). Mạch nhân quả một chiều: nghịch lý ớt không nóng, chim không thấy cay, câu hỏi 'lừa não?' 6 s → cơ chế công tắc báo nóng, chìa khoá giả, Nobel (8–21 s) → tiến hoá: thí nghiệm chuột/chim, gieo hạt, vị cay là vũ khí (21–38 s) → con người: 2 tỷ người, tàu lượn (38–51 s) → mẹo: nước không ăn thua, uống sữa, lửa ảo vòng về câu móc (51–63 s) → ngắt 1 s → nối tập sau tỏi → theo dõi. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 2,1 s (69,6–71,7 s, đuôi màn kết), không đoạn nào ≥ 4 s. Bản đầu có 4,1 s (địa cầu) và 4,8 s (dầu nước) → đã tăng chuyển động ở 06 (chấm nhấp nháy + nảy, sóng nước trôi rộng, giọt dầu nảy), dựng lại 07–10 và duyệt lại từng cổng. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('ớt không hề nóng!', 'chim không thấy cay!', 'lừa não?', 'công tắc báo nóng', 'chìa khoá giả!', 'Nobel 2021', 'chuột hay chim?', 'chuột né, chim ăn', 'chim gieo hạt', 'vị cay là vũ khí!', 'hơn 2 tỷ người', 'tưởng nguy, mà an toàn', 'mê cái bẫy', 'nước không ăn thua', 'uống sữa!', 'lửa ảo!', 'vũ khí giấu kín', 'Cảm ơn bạn đã xem!', 'THEO DÕI'); nhãn loạt 'Vị giác kỳ lạ #1' đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: kênh bỏ nhãn AI trên video từ 08/12/2026 theo quyết định chủ dự án (không còn brand.ai_disclosure, DSN-A12 tự bỏ qua); khung cuối không có nhãn, đúng quyết định. Chủ dự án tự gắn nhãn AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 89/100.<br>- Nội dung 19/20: chuỗi 4 tầng nối nhân quả, mỗi tầng trả lời câu hỏi tầng trước; nguồn Nobel 2021, Nature 2001, Rozin 2013, Penn State 2019/2024; bỏ ý 'não tiết chất giảm đau' vì thiếu nguồn. Trừ 1: chưa nói ớt xanh/đỏ cùng loài khác nhau ra sao (quy ước màu ở đĩa thí nghiệm).<br>- Hình ảnh 17/20: khung 0 tương phản mạnh, ớt đỏ đúng bản duyệt, cảnh chim/chuột rõ. Trừ 3: tàu lượn và người còn đơn giản; lưỡi hơi trừu tượng.<br>- Âm thanh 18/20: −13,9 LUFS, đỉnh −1,5 dBFS; giọng 4,62 âm tiết/giây (tempo 1.02 cho đúng nhịp chậm), chọn lượt nhấn nhá; SFX thấp hơn giọng ≥ 7,1 dB. Trừ 2: vài đoạn có dư âm nhỏ ở 10 ms cuối; chủ dự án chưa nghe xác nhận.<br>- Nhịp độ 18/20: câu hỏi chính 6,1 s, đổi hình 3–5 s, không đoạn tĩnh ≥ 2,1 s, ngắt 1 s trước câu nối. Trừ 2: dài 71,8 s, hơn các tập động vật.<br>- Hoàn thiện 17/20: phụ đề khớp 100%, nhãn loạt, màn kết. Trừ 3: huy chương chưa gắn với hình công tắc.<br>3 việc cải thiện: (1) giữ tập dưới 65 s bằng câu ngắn hơn; (2) nhân vật người trong cảnh cần chi tiết hơn; (3) gắn hình minh hoạ Nobel với chính chiếc công tắc. |
