# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** toi-min-hai-ngan
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-15T23:24:52+07:00 · **Chốt:** 2026-12-15T23:25:02+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:d6ef6ddde7bd` |
| `09_mix/manifest.json` | `a7140f0fc35a5320` |
| `01_script/script.yaml` | `8c3aa834954e10d6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.6 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 63.633s, tiếng 63.633s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 15 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.2 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 15/15 đoạn giọng; phụ đề master trùng từng chữ với script.yaml (244/244 từ). Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (16 khung hình + khung cuối). Mạch nhân quả một chiều: nghịch lý tỏi nguyên không mùi, ăn qua ống vẫn thở mùi tỏi, câu hỏi 'mùi từ đâu?' 9,5 s → mìn hai ngăn, vỡ vách (12–22 s) → tự vệ, cắn là nổ (22–30 s) → vào máu, lên phổi, giải chuyện ống thông, cả ngày sau (30–43 s) → mẹo đập rồi chờ, nhai táo; câu kết vòng về câu móc (43–55 s) → ngắt 1 s → nối tập sau hành → theo dõi. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 2,2 s (61,3–63,5 s, đuôi màn kết), không đoạn nào ≥ 4 s. Bản render đầu có 4,9 s đứng hình ở cảnh ống thông → đã tăng chuyển động ở 06, dựng lại 07–10 và duyệt lại từng cổng. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('tỏi nguyên không mùi!', 'không qua miệng!', 'mùi từ đâu?', 'mìn hai ngăn', 'vỡ vách, bùng mùi!', 'vũ khí tự vệ', 'cắn là nổ!', 'vào máu', 'thở ra từ phổi', 'cả ngày sau!', 'đập rồi chờ', 'nhai táo sống!', 'nổ khi bị tấn công', 'nổ vào mắt', 'Cảm ơn bạn đã xem!', 'THEO DÕI'); nhãn loạt 'Vị giác kỳ lạ #2' đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: kênh bỏ nhãn AI trên video từ 08/12/2026 theo quyết định chủ dự án (không còn brand.ai_disclosure, DSN-A12 tự bỏ qua); khung cuối không có nhãn, đúng quyết định. Chủ dự án tự gắn nhãn AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 89/100.<br>- Nội dung 19/20: chuỗi 4 tầng nối nhân quả; chuyện ống thông năm 1936 mở ở câu móc và được giải ở tầng con người; nguồn Molecules 2021, J Food Sci 2016, ACS 2007, Purdue. Trừ 1: 'chờ mười phút' là mẹo bếp, nguồn chỉ xác nhận đập trước khi nấu có lợi (lời nói 'chừng').<br>- Hình ảnh 17/20: khung 0 tương phản mạnh, mặt cắt mìn hai ngăn rõ ý. Trừ 3: bệnh nhân và cơ thể còn giản lược; sâu nhỏ.<br>- Âm thanh 18/20: −14,0 LUFS, đỉnh −1,6 dBFS; câu ngắn, nghỉ câu 0,4 s, nghỉ hỏi 0,5 s, 4,31 âm tiết/giây tính cả nghỉ — đúng dặn 'nhịp nhàng, ngắt quãng'; SFX thấp hơn giọng ≥ 16 dB. Trừ 2: vài đoạn có dư âm nhỏ ở 10 ms cuối; chủ dự án chưa nghe xác nhận.<br>- Nhịp độ 18/20: đổi hình 3–5 s, không đoạn tĩnh ≥ 2,2 s, ngắt 1 s trước câu nối. Trừ 2: câu hỏi chính vào ở 9,5 s, muộn hơn mốc 7–8 s vì nhịp chậm hơn.<br>- Hoàn thiện 17/20: phụ đề khớp 100%, nhãn loạt, màn kết. Trừ 3: bàn chải và đồng hồ cùng khung hơi rời rạc.<br>3 việc cải thiện: (1) rút câu 2 để câu hỏi chính về trước giây 8 dù nhịp chậm; (2) vẽ người chi tiết hơn; (3) gộp hình 'cả ngày sau' thành một hình ảnh duy nhất. |
