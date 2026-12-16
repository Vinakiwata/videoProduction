# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** dua-an-luoi
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-16T22:09:08+07:00 · **Chốt:** 2026-12-16T22:09:26+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:0f37308a24e7` |
| `09_mix/manifest.json` | `e62a4d4c815ca01f` |
| `01_script/script.yaml` | `4b2d08346a69fe7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.4 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 88.133s, tiếng 88.133s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 21 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.2 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 21/21 đoạn giọng; phụ đề master trùng từng chữ với script.yaml (340/340 từ). Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và khung trích render (/tmp/du_rnd.png). Mạch một chiều: khung 0 dứa cắn + kéo nhảy + câu đảo ngược → bằng chứng thạch 2,5 s → câu hỏi tươi/hộp 6,6 s → lời hứa dạ dày 11,2 s → câu trả lời đầu tiên 15,6 s (kéo cắt đạm, thạch mất khung, lớp nhầy, kim) → nhiệt bẻ cong kéo, mẹo nướng (31–42 s) → câu hỏi giữa video 'vì sao mang kéo?' 42,3 s (giả thuyết chống sâu, ướp thịt, ướp ngắn) → dạ dày 59 s (pepsin, lớp nhầy, tế bào thay mới, lưỡi tự lành) → câu kết vòng 'dứa ăn bạn thật' → ngắt 1 s → nối tập chuối → theo dõi. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 2,2 s (85,8–88,0 s đuôi màn kết), 1,5 s (29,6–31,1 s kim); không đoạn nào ≥ 4 s; freezedetect 3 s ở render không có. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('dứa ăn lại bạn?', 'tươi: không đông', 'dạ dày tự ăn mình?', 'kéo cắt đạm', 'nhiệt bẻ cong kéo', 'vì sao mang kéo?', 'khiên nhầy', 'Cảm ơn bạn đã xem!', 'THEO DÕI'); nhãn loạt 'Vị giác kỳ lạ #4' đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: kênh bỏ nhãn AI trên video từ 08/12/2026 theo quyết định chủ dự án (không còn brand.ai_disclosure, DSN-A12 tự bỏ qua); khung cuối không có nhãn, đúng quyết định. Chủ dự án tự gắn nhãn AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 90/100.<br>- Nội dung 19/20: mở đầu 4 bước và bài học giữ chân (khung 0 động, bằng chứng tự làm ở nhà, không lộ đáp án, trả lời đầu tiên 15,6 s); 4 góc nối nhân quả có chứng cứ (thạch tươi/hộp, nhiệt, giả thuyết nói rõ chưa chắc, ướp thịt, lớp nhầy dạ dày, tế bào ba ngày); có góc chạm người xem (dạ dày, lưỡi tự lành, hai mẹo). Trừ 1: góc 'vì sao cây có kéo' chỉ có giả thuyết.<br>- Hình ảnh 17/20: dứa và kéo vẽ mới nhất quán, khung 0 chuyển động, sơ đồ rõ. Trừ 3: cảnh bếp sàn nâu chiếm nhiều, vật hơi nhỏ; sơ đồ kim li ti đơn giản.<br>- Âm thanh 18/20: −14,0 LUFS, đỉnh −1,4 dBFS; độ to từng đoạn lệch chuẩn 0,9 LU; đếm âm tiết 0,87–1,06; SFX thấp hơn giọng ≥ 10 dB. Trừ 2: chủ dự án chưa nghe xác nhận.<br>- Nhịp độ 19/20: 88,1 s trong khung 75–90 s; đổi hình 3–5 s, nghỉ 1,1 s khi chuyển vấn đề, không đoạn tĩnh ≥ 2,2 s. Trừ 1: phần dạ dày ba câu dài liền nhau.<br>- Hoàn thiện 17/20: phụ đề khớp 100%, nhãn loạt, màn kết. Trừ 3: vài dòng phụ đề ngắt chưa đẹp ('có / trong dứa tươi', 'lớp nhầy / dày'); 'brô mê lanh' hiện phiên âm trên phụ đề.<br>3 việc cải thiện: (1) cảnh bếp thu sàn, phóng to vật chính; (2) phụ đề hiện tên khoa học đúng chính tả thay cho phiên âm; (3) tránh ngắt dòng phụ đề giữa cụm. |
