# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** cu-khong-dao-mat
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-22T22:37:47+07:00 · **Chốt:** 2026-12-22T22:37:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:8d169b3301d0` |
| `09_mix/manifest.json` | `d62e1a305e9086de` |
| `01_script/script.yaml` | `960ba56674f7b5d4` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 72.767s, tiếng 72.766s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 18 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 4.6 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md KHỚP 18/18 đoạn giọng; 295 từ phụ đề = 295 từ kịch bản. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem contact.png và mobile.png như người xem: móc hai ống mắt → không đảo → quay 270° → người rách mạch → xương cổ → 5% → gom sáng → nhìn hai mắt → 7 và 14 đốt → mạch máu → Johns Hopkins 2013 → 4 mẹo đánh số → chốt → cảnh báo → tập sau khỉ đít đỏ → kết. Số thứ tự trên nhãn và trong X quang giúp không lạc; không chỗ phải tua lại. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.png: không đoạn đỏ; một đoạn vàng 40,4–45,3 s (mẹo 1, đốt sống: động mạch lắc trong lỗ, vạch đo sáng tắt, lời nói thông tin mới), đoạn tĩnh dài nhất 4,6 s; RND-A04 (freezedetect -60 dB, 4 s) đạt. Còn lại đổi hình mỗi 2–5 s. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png 400 px: mọi nhãn đọc được, kể cả nhãn loạt 48 px và số trong vòng X quang. Tiếng -14,0 LUFS, đỉnh -1,8 dBFS, LRA 2,8 LU; SFX thấp hơn giọng ≥ 17 dB; giọng tốc độ gốc 1,04. Chủ dự án nghe lại trên điện thoại. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Tổng 88/100. Nội dung 19/20: móc bằng điều ít người biết (mắt hình ống) rồi nghịch lý chạm tới người xem (người sẽ rách mạch máu) và lời hứa trước giây 14; bốn đặc điểm lấy từ nghiên cứu Johns Hopkins 2013 với 7 nguồn; trừ 1 vì phần mắt (S02) và phần cổ (S03–S04) nối nhau chưa thật chặt. Hình ảnh 17/20: cú vẽ như cú lợn rừng thật, X quang hộp sọ và cột 14 đốt rõ; trừ 3 vì các sơ đồ nền xanh (đốt sống, mạch nối, cảnh báo) còn đơn giản và cột cổ dùng lại 3 lần. Âm thanh 18/20: giọng tốc độ gốc, mọi câu vào lời sạch (0,06–0,13 s), 4 lượt mỗi câu; trừ 2 vì chưa nghe bằng tai. Nhịp độ 17/20: 72,8 s trong ±15% của 70 s; trừ 3 vì đoạn mẹo 1 chuyển động nhẹ 4,6 s và cue 22 hiện sớm 0,42 s. Hoàn thiện 17/20: phụ đề khớp 18/18, ảnh bìa có điều lạ và nhãn loạt; trừ 3 vì phụ đề ngắt giữa cụm 'chụp mạch / máu'. Ba việc nên cải thiện: (1) viết dấu phẩy trong câu dài để phụ đề không ngắt giữa cụm; (2) mỗi sơ đồ nền xanh cần một vật chuyển động lớn ngay từ đầu khung; (3) có thêm một cảnh cú thật ở giữa video để đỡ lặp sơ đồ. |
