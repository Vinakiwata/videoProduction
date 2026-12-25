# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** khi-dit-do
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-25T15:55:51+07:00 · **Chốt:** 2026-12-25T15:56:19+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:4e9767ba9149` |
| `09_mix/manifest.json` | `f725410a81ca9140` |
| `01_script/script.yaml` | `bdcc618a7d49d4d7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.2 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 61.200s, tiếng 61.200s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 15 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.9 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md khớp 15/15 đoạn giọng; 252 từ phụ đề = 252 từ kịch bản. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem contact.png và mobile.png như người xem: khỉ trên cành với mông đỏ → khỉ đỏ dần theo mùa → mắt khỉ nhìn → bầy khỉ Cát Bà da trần → mặt cắt da nhiều mạch máu → màu của máu → máu dồn về → hai ảnh mặt đực đỏ/nhạt → khỉ cái nhìn lâu hơn → khỉ cái tiến lại con đỏ → khỉ cái ửng đỏ → né áo đỏ → vòng tránh, lấy chuối của áo xanh → mắt khỉ, mắt người, dải màu da → về lại khỉ trên cành → hươu → kết. Một mạch, mỗi khung một ý. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.png: không đoạn vàng hay đỏ; đoạn tĩnh dài nhất 3,9 s (dưới ngưỡng 4 s), các cảnh có chuyển động nhỏ liên tục (máu chạy, khỉ cái tiến, chấm chạy đường vòng). RND-A04 đạt. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png 400 px: mọi nhãn đọc được, kể cả nhãn loạt 48 px; hai ảnh mặt đực khác độ đỏ rõ. Tiếng -14,0 LUFS, đỉnh -2,2 dBFS, LRA 2,4 LU; SFX thấp hơn giọng ≥ 14 dB; giọng tempo 1,04. Chủ dự án nghe lại trên điện thoại. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Tổng 87/100. Nội dung 18/20: câu móc gỡ hiểu lầm 1,8 s, hình 'biển quảng cáo' và lời hứa 'đôi mắt của những con khỉ khác' trước giây 10, thí nghiệm cụ thể, móc lại 'Lạ hơn nữa' chạm tới mắt người xem; 7 nguồn (5 bài báo khoa học); trừ 2 vì câu móc chưa có 'bạn'. Hình ảnh 17/20: mọi khung tràn mép (0% khung có hai cạnh phẳng), khỉ một kiểu xuyên suốt, khung đầu nói được ý khi tắt tiếng; trừ 3 vì mặt cắt da giữ gần như nguyên hình qua 3 khung (15,1–23,7 s) và hươu teaser nhỏ. Âm thanh 17/20: 15 đoạn đủ âm tiết (0,88–1,04), CTA chọn lại lượt t2; trừ 3 vì chưa nghe bằng tai, riêng từ 'hormone' gửi TTS nguyên chữ chưa kiểm cách đọc. Nhịp độ 18/20: 61,2 s, 19 khung, đổi khung trung bình 3,2 s, tĩnh dài nhất 3,9 s; trừ 2 vì dài hơn mục tiêu 1,2 s. Hoàn thiện 17/20: phụ đề khớp 100% từ, logo và lời mời theo tên kênh mới; trừ 3 vì hai chỗ ngắt dòng giữa cụm. Ba việc cải thiện: (1) chủ dự án nghe 'hormone' ở S02-03, sai thì khai 'hoóc môn' và thu lại riêng đoạn; (2) cho mặt cắt da đổi góc/zoom giữa các khung; (3) câu móc có 'bạn' như luật giữ chân. |
