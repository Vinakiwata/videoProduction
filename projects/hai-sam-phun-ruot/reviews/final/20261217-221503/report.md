# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** hai-sam-phun-ruot
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-17T22:15:03+07:00 · **Chốt:** 2026-12-17T22:15:24+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:39a2d85e1980` |
| `09_mix/manifest.json` | `96040829f1c411fb` |
| `01_script/script.yaml` | `849ecb717f01165f` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.1 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 79.033s, tiếng 79.033s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 24 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.1 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md và đối chiếu bằng script: phụ đề khớp kịch bản 314/314 từ, đủ 24 đoạn giọng cùng khoảng ngắt S05-06. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem mobile.png theo thứ tự như người xem: phun cả ruột ra ngoài → không phải tự sát → vẫn sống? → mọc lại trong 6 tuần → chậm, không vũ khí → da cứng gấp 10 lần → chiêu cuối → bóp mạnh thân → mềm ra rồi rách → đẩy ra qua hậu môn → còn nữa! → dài gấp 20 lần → dính chặt, có độc → hải sâm bò đi → như thằn lằn bỏ đuôi → mọc từ dải màng → … → nuốt mồi bằng mắt?; mạch ý liền, không khung lạc. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | final build: đoạn tĩnh dài nhất 2,1 s, dưới 4 s, không đoạn vàng hay đỏ. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png ở 400 px: mọi nhãn đọc được, hải sâm nhận ra ngay ở cỡ nhỏ (gai, xúc tu). Giọng từng đoạn −16,2 LUFS; master −14,0 LUFS, đỉnh −2,1 dBFS. Câu S05-04 đọc nhanh: chủ dự án nghe lại trên loa điện thoại. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Chấm theo người xem — Nội dung 18/20 (nghịch lý tự sát/thoát thân rõ, trả lời ở 9 s, sợi dính làm câu móc giữa, chi tiết thở bằng hậu môn đáng chia sẻ, mẹo có lý do); Hình ảnh 17/20 (hải sâm có gai, xúc tu, chân ống, góc nhìn càng cua mới; mặt cắt còn đơn giản, kính lúp hơi to so với thân); Âm thanh 17/20 (độ to đều −16,2 LUFS, SFX thấp hơn giọng 9–25 dB; S05-04 đọc nhanh 5,25 âm tiết/giây); Nhịp 18/20 (25 khung trong 79 s, tĩnh dài nhất 2,1 s); Hoàn thiện 17/20 (cua ở S02-03 chưa thật sự kẹp vào thân). Tổng 87/100. Cải thiện: vẽ cua kẹp thật vào đuôi; mặt cắt nhiều chi tiết hơn; nhờ giọng đọc chậm lại ở câu có nhiều âm tiết ngắn. |
