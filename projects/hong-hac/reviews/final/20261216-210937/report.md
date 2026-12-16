# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** hong-hac
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-16T21:09:37+07:00 · **Chốt:** 2026-12-16T21:09:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:2957dc4c3ab8` |
| `09_mix/manifest.json` | `dbc8f0ce057b2e0c` |
| `01_script/script.yaml` | `3b570b7f7c5df69a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.6 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 96.233s, tiếng 96.233s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 24 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.8 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 24/24 đoạn giọng; phụ đề master trùng từng chữ với script.yaml (381/381 từ). Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và khung trích render (/tmp/hh_rnd.png). Mạch một chiều: khung 0 mớm sữa đỏ + câu đảo ngược → bằng chứng (tưởng chảy máu, con xám, bố mẹ phai) → câu hỏi 10,6 s → lời hứa cà rốt 14,4 s → câu trả lời đầu tiên 17,6 s (không tự làm màu, sắc tố cà rốt, tảo–tôm–lông, vườn thú, tấm gương) → sữa đỏ chở màu sang con (37,8–53 s) → câu móc giữa video 'biết trang điểm' 53,4 s (tuyến dầu, cọ lông, Tây Ban Nha đo) → góc người xem cà rốt (70–83 s) → câu kết vòng về sữa đỏ → ngắt 1 s → nối tập bọ Namib → theo dõi. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 3,8 s (89,3–93,1 s bọ Namib teaser), 2,7 s (38,1–40,8 s sơ đồ hai mỏ), 2,1 s (đuôi màn kết); không đoạn nào ≥ 4 s; freezedetect 3 s ở render không có. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('sữa đỏ như máu?', 'tưởng chảy máu!', 'hồng từ đâu ra?', 'sắc tố của cà rốt', 'tảo, tôm, lông', 'màu chảy sang con', '2–3 năm mới hồng', 'biết trang điểm!', 'cọ càng nhiều, càng đậm', 'mắt vẫn trắng', 'Cảm ơn bạn đã xem!', 'THEO DÕI'); nhãn loạt 'Động vật kỳ lạ #12' đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: kênh bỏ nhãn AI trên video từ 08/12/2026 theo quyết định chủ dự án (không còn brand.ai_disclosure, DSN-A12 tự bỏ qua); khung cuối không có nhãn, đúng quyết định. Chủ dự án tự gắn nhãn AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 89/100.<br>- Nội dung 19/20: mở đầu 4 bước và bài học giữ chân (khung 0 động, không lộ đáp án, trả lời đầu tiên 17,6 s, không đoạn đoán sai); 4 góc nối nhân quả có chứng cứ (vườn thú trộn sắc tố, thí nghiệm Tây Ban Nha, Cleveland Clinic); có góc chạm người xem. Trừ 1: chưa nói vì sao chim mẹ chấp nhận phai (đánh đổi sinh sản) sâu hơn.<br>- Hình ảnh 17/20: hồng hạc vẽ mới nhất quán, khung 0 chuyển động, sơ đồ rõ. Trừ 3: tư thế cọ lưng và mớm cận còn giản lược; sơ đồ hai mỏ hơi trống.<br>- Âm thanh 18/20: −13,9 LUFS, đỉnh −1,6 dBFS; độ to từng đoạn lệch chuẩn 0,9 LU (đều, không --lively); đếm âm tiết 0,88–1,06; SFX thấp hơn giọng ≥ 14 dB. Trừ 2: chủ dự án chưa nghe xác nhận.<br>- Nhịp độ 17/20: đổi hình 3–5 s, nghỉ 1,1 s khi chuyển vấn đề, không đoạn tĩnh ≥ 4 s. Trừ 3: tổng 96,2 s vượt khung 75–90 s.<br>- Hoàn thiện 18/20: phụ đề khớp 100%, nhãn loạt, màn kết. Trừ 2: phụ đề cue 6 xuống dòng giữa 'cà / rốt'; ít SFX ở nửa sau.<br>3 việc cải thiện: (1) giữ tổng ≤ 90 s bằng cách viết kịch bản ước tính ~78 s khi nghỉ 1,1 s; (2) thêm điểm nhấn âm thanh ở nửa sau; (3) tránh từ ghép bị ngắt dòng phụ đề. |
