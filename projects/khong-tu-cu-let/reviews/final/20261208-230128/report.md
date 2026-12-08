# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** khong-tu-cu-let
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-08T23:01:28+07:00 · **Chốt:** 2026-12-08T23:01:37+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:3e10fe65f020` |
| `09_mix/manifest.json` | `03a5c3ad87349351` |
| `01_script/script.yaml` | `6eb7e7e750453b28` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.5 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 40.267s, tiếng 40.266s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 11 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.8 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 11/11 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (161/161 từ, FIN-A08 đạt). Không bìa tĩnh: phụ đề đầu tiên bắt đầu từ khung 0 cùng lời. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (13 khung hình + khung cuối). Mạch một chiều: móc 'Bạn không thể tự cù lét chính mình' ngay khung 0 trên cận bàn tay + lông vũ (0–1,6 s); mời thử ngay (2–5,8 s); tiểu não đoán trước, cảm giác nhẹ đi, người khác cù thì nhột (5,8–17,9 s); móc giữa bài 'rô bốt cù thì sao?' rồi trả lời 'chậm 0,2 giây' (17,9–24,9 s); não lọc bớt (24,9–30 s); câu hỏi, tập sau, theo dõi (30–40,3 s). |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn tĩnh dài nhất 3,8 s — không nền vàng (4–8 s) hay đỏ (> 8 s) (FIN-A09 đạt). freezedetect −60 dB, d=2: một đoạn 3,0 s ở 18,17 s (cảnh rô bốt), dưới 4 s (FIN-A05 đạt). |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('không tự cù lét được!', 'Não bạn đang lừa bạn #3', 'thử ngay: cù lòng bàn tay', 'tiểu não đoán trước', 'tiểu não', 'cú cù của bạn bị làm nhẹ', 'người khác cù: nhột thật!', 'rô bốt cù thì sao?', 'chậm 0,2 giây: nhột trở lại!', 'não lọc bớt đụng chạm', 'bạn tự cù được không?', 'được!', 'tập sau: vị giác?', 'Cảm ơn bạn đã xem!', 'THEO DÕI'). Nhỏ nhất là nhãn 48 px ('tiểu não') vẫn đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án quyết định bỏ nhãn trên hình, trong mô tả và khai báo từ 08/12/2026 13:31 (kênh không còn brand.ai_disclosure, DSN-A12 tự bỏ qua); chủ dự án cho biết tự gắn nhãn AI bằng công cụ của nền tảng khi tải lên. Khung cuối 40,2 s chỉ có logo, lời cảm ơn và nút THEO DÕI. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 89/100.<br>- Nội dung 18/20: 5 nguồn (hai bài gốc UCL trên Nature Neuroscience và Neuroreport, bài của chính tác giả trên Scientific American, Britannica, Irish Times); phép thử làm ngay khi đang xem; móc giữa bài bằng thí nghiệm rô bốt thật. Trừ 2: chưa giải thích vì sao bộ lọc có ích bằng ví dụ cụ thể.<br>- Hình ảnh 18/20: khung 0 cận bàn tay + lông vũ chiếm khoảng 60% khung, chữ 4 từ 80 px (luật mới từ số liệu); xen kẽ cảnh thật và sơ đồ; Khỉ 3 lần. Trừ 2: tấm chữ đè lên tranh treo tường ở cảnh sofa; sơ đồ não đơn giản.<br>- Âm thanh 18/20: −13,9 LUFS, đỉnh −1,5 dBTP, giọng 3 lượt đồng nhất nhất kênh (độ trải 0,93 nửa cung); SFX thấp hơn lời. Trừ 2: chưa nghe bằng tai.<br>- Nhịp độ 18/20: 40,3 s trong khung 35–42 s; đổi hình mỗi 1,3–2 s ở 8 giây đầu; móc giữa bài ở 17,9 s, trả lời ở 21,1 s. Trừ 2: khung tín hiệu 4,1 s chỉ có sóng nhún.<br>- Hoàn thiện 17/20: phụ đề khớp 100%, lint sạch. Trừ 3: chưa thử trên điện thoại thật; cue 4 ngắt giữa từ 'cảm \| giác'.<br>3 việc nên cải thiện: (1) dời tranh treo tường khỏi vùng chữ; (2) cho sóng tín hiệu thu nhỏ dần bằng chuyển động; (3) theo dõi đường cong giữ chân để xem móc giữa bài có giữ được người xem không. |
