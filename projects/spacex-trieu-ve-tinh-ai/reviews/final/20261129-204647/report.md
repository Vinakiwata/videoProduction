# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-11-29T20:46:47+07:00 · **Chốt:** 2026-11-29T20:47:00+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:e1db7b78b19c` |
| `09_mix/manifest.json` | `bc9106474802edeb` |
| `01_script/script.yaml` | `fbe4d1eb19a56215` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.1 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 105.533s, tiếng 105.533s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 18 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 7.4 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 18/18 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (415/415 từ, FIN-A08 đạt). Đoạn lặng S02-03 đúng 0,6 s như kịch bản; ảnh bìa S01-00 1 giây. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (20 khung hình + khung cuối). Mạch đi một chiều:<br>- tin: Mỹ cho phép phóng 1 triệu vệ tinh, không phải internet mà là trung tâm dữ liệu AI (0–13 s);<br>- quy mô: 17.000 hiện có, gấp gần 60 lần, Starmind 500–1.000 km (13–27 s);<br>- vì sao lên trời: trung tâm dữ liệu ngốn điện, nước; quỹ đạo ranh giới ngày đêm luôn có nắng; 175 kW mỗi vệ tinh, nối bằng laser (27–48 s);<br>- cái bẫy: vũ trụ không lạnh, chỉ toả nhiệt bằng bức xạ, 1 MW cần 1.600 m² (48–66 s);<br>- va chạm và phản đối, kế hoạch rác chưa duyệt (66–80 s);<br>- mốc hạn 2033/2040, 'có điều kiện, chưa chắc làm được' + ba câu hỏi bỏ ngỏ (80–94 s) → mời bình luận → kết.<br>Chỗ khó nhất là 48–55 s (chân không không mang nhiệt đi): hai ô so sánh quạt/nước với tấm bức xạ giúp nắm ý. Video giữ đúng khung tin: giấy phép có điều kiện, không hứa thành công. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 7,4 s (80,5–87,9 s, dòng thời gian S05-01: các mốc nhỏ hiện lần lượt ở 82,4 / 83,6 / 84,5 / 85,5 s nhưng diện tích nhỏ nên dưới ngưỡng 0,002), 4,2 s (9,1–13,3 s, 'Nghe như phim viễn tưởng': chỉ sao nhấp nháy) và 4,1 s (38,8–42,9 s, ngày đêm: vệ tinh dập dềnh) — nằm trong dải cảnh báo 4–8 s, có lời liên tục, không đoạn > 8 s; FIN-A09 và RND-A04 đạt. Còn lại cứ 2–4 s có thay đổi: cue mới, chuyển cảnh, vệ tinh chạy vòng, laser, quạt quay. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: '25/11/2026 — được phép', 'trung tâm dữ liệu AI trên trời', 'hiện có khoảng 17.000', 'gấp gần 60 lần', 'nhà kho đầy máy tính', 'tốn điện, tốn nước', 'nắng gần như liên tục', 'vũ trụ không "lạnh"?', 'bay sát nhau tăng tới 10.000 lần', 'mốc hạn của giấy phép', 'được phép, chưa chắc làm được', 'Cảm ơn bạn đã xem!' đều đọc rõ. Nhỏ nhất là '17.000', '1 triệu' cạnh lưới khối, nhãn mốc dòng thời gian và 'khoảng 175 kW mỗi vệ tinh': đọc được nhưng sát ngưỡng. Chữ vẽ sẵn trong SVG chỉ có ảnh bìa ('1 TRIỆU' rất to) và nút THEO DÕI. Tiếng: master −14,0 LUFS, đỉnh thực −2,1 dBFS, SFX thấp hơn giọng 9–28 dB khi có lời. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 105,5 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên sẽ kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 85/100.<br>- Nội dung 18/20: tin nóng 25/11/2026 kể đúng khung có điều kiện, 8 nguồn (TechCrunch, Via Satellite, Al Jazeera, CBC, DCD, Scientific American ×2, WEF); mỗi con số có so sánh cầm nắm được (gấp 60 lần, 4 sân bóng rổ). Trừ 2 vì nhiều số liền nhau ở 42–66 s (175 kW, 1 MW, 1.600 m²) có thể nặng với học sinh, và chưa nói vì sao AI cần nhiều máy tính đến vậy.<br>- Hình ảnh 17/20: ảnh bìa làm lại thành tranh trọn khung (Trái Đất, dòng vệ tinh, '1 TRIỆU' rất to), vành vệ tinh dày làm sợi chỉ mở–kết, Khỉ 3 lần. Trừ 3 vì nhiều khung sơ đồ nền xanh đậm còn trống nửa dưới (S03-01/02, S04-02, S05) và nhãn số nhỏ sát ngưỡng.<br>- Âm thanh 17/20: giọng sạch, đúng chữ (kiểm bằng đếm âm tiết 0,88–1,08), cao độ trải 2,46 nửa cung, −14 LUFS, 7 SFX đúng lúc. Trừ 3 vì chưa ai nghe bằng tai trước bản cuối, tên riêng đọc Việt hoá ('sờ pây ếch', 'sờ ta mai') có thể nghe lạ, không nhạc nên hơi khô.<br>- Nhịp độ 16/20: 105,5 s, móc tin trong 4 s, chuyển ý đều. Trừ 4 vì dòng thời gian 80–88 s ít chuyển động (7,4 s dưới ngưỡng) và hai đoạn 4 s chỉ có sao nhấp nháy.<br>- Hoàn thiện 17/20: mọi cổng đạt, phụ đề khớp 415/415 từ và không ngắt giữa cụm (luật mới có test), nhãn AI, màn kết THEO DÕI đúng lời CTA, không logo hãng. Trừ 3 vì Khỉ ở 20–22 s và Trái Đất ở 98 s bị camera zoom đẩy sát mép, nhãn nhỏ ở lưới khối.<br>Ba việc nên cải thiện nhất: (1) dòng thời gian cho mỗi mốc một chuyển động lớn (chấm chạy dọc trục, mốc phóng to) thay vì chấm nhỏ; (2) lấp nửa dưới các khung sơ đồ bằng cảnh (Trái Đất, đường chân trời) hoặc đưa hình xuống giữa vùng an toàn; (3) giãn các con số kỹ thuật bằng một câu ví dụ đời thường trước mỗi số. |
