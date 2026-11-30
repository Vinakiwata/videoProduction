# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-11-29T21:51:27+07:00 · **Chốt:** 2026-11-29T21:51:42+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:deb3a5eb1879` |
| `09_mix/manifest.json` | `15c7ae079a38e6b8` |
| `01_script/script.yaml` | `50fbde90c412c7a9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 113.400s, tiếng 113.400s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 20 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.9 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 20/20 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml bản 2 (439/439 từ, FIN-A08 đạt). Đoạn lặng S02-03 đúng 0,6 s như kịch bản; ảnh bìa S01-00 1 giây. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (25 khung hình + khung cuối). Mạch đi một chiều và có móc giữ người xem:<br>- nghịch lý 'đưa cả trung tâm dữ liệu lên vũ trụ' → tin thật (nước Mỹ bật đèn xanh, 1 triệu vệ tinh) → mở bí mật 'bài toán khó nhất, để dành đến cuối' (0–17 s);<br>- quy mô: gấp 100 lần Starlink, điện gấp đôi cả Việt Nam (18–33 s);<br>- vì sao lên trời: AI đói điện = 100.000 hộ, tốn nước; quỹ đạo nắng liên tục; vệ tinh thử đã chào 'Xin chào, người Trái Đất!' (33–56 s);<br>- trả bí mật: vũ trụ lạnh mà làm mát khó nhất — 'Sai!', chân không như phích nước, 4 sân bóng rổ tản nhiệt (57–78 s);<br>- rủi ro và điều kiện: va chạm ×10.000, Amazon chê 'chỉ là tham vọng', mốc 2033/2040, kế hoạch rác chưa duyệt (79–101 s);<br>- câu hỏi chọn phe SpaceX hay Amazon → theo dõi (102–113 s).<br>Vòng lặp mở ở 12,6 s được đóng ở 57 s; các so sánh đều là thứ người xem Việt cầm nắm được. Giữ đúng khung tin 'có điều kiện', không hứa thành công. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 3,9 s (20,1–24,0 s, khối Starlink: chỉ có khối và nhãn, sao nhấp nháy, camera tiến 6 %), các đoạn khác ≤ 3,4 s (53,6–57,0 lời chào; 66,8–70,1 phích; 81,2–84,6 quỹ đạo; 87,9–91,0 phản đối; 102,9–106,0 Trái Đất kết) — không còn đoạn nào trong dải cảnh báo 4–8 s (bản 1 có 7,4 s ở dòng thời gian); FIN-A09 và RND-A04 đạt. Cứ 2–4 s có thay đổi: cue mới, chuyển cảnh, chấm mốc nảy, nhà máy điện bật, kim đồng hồ quay. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: 'máy tính… lên vũ trụ?!', '25/11/2026 — được phép', 'SpaceX: 1 triệu vệ tinh', 'bài toán khó nhất?', '1 triệu lớn cỡ nào?', 'Starlink: 10.000', '× 100', 'gấp đôi!', 'AI rất đói điện', '= 100.000 hộ gia đình', 'nắng gần như liên tục', 'Sai!', 'giống cái phích nước', 'bay sát nhau tăng tới 10.000 lần', 'giấy phép có điều kiện', 'giấc mơ quá lớn?', 'Cảm ơn bạn đã xem!' đều đọc rõ. Nhỏ nhất là 'cả Việt Nam: 87.600 MW', '1 triệu vệ tinh: 175.000 MW', '1 MW cần khoảng 1.600 m²', 'AI đã chạy trên quỹ đạo', 'vũ trụ lạnh, dễ làm mát?' (52 px): đọc được nhưng sát ngưỡng. Chữ vẽ sẵn trong SVG chỉ có ảnh bìa ('1 TRIỆU' rất to) và nút THEO DÕI. Tiếng: master −14,0 LUFS, đỉnh thực −1,8 dBFS, SFX thấp hơn giọng 9–29 dB khi có lời. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 113,4 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên sẽ kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 89/100 (bản 1: 85).<br>- Nội dung 19/20: móc nghịch lý + bí mật để dành được trả đúng chỗ; mỗi số có so sánh gần gũi có nguồn (Starlink ×100 — Scientific American; điện gấp đôi cả Việt Nam — EVN; 100.000 hộ — IEA; phích nước); chi tiết lạ có thật (vệ tinh chào 'Xin chào, người Trái Đất!' — GeekWire); đúng cơ quan cấp phép; 12 nguồn. Trừ 1 vì đoạn 26–33 s dồn hai con số MW liền nhau.<br>- Hình ảnh 17/20: hình cụ thể cho từng ý (nhà kho bay lên, lưới 100, nhà máy điện, phích, chấm mốc), Khỉ 3 lần, vành vệ tinh mở–kết. Trừ 3 vì nhiều khung sơ đồ vẫn trống phần dưới vùng an toàn (S02-01, S03-01, S05-02, S05-04) và vài nhãn 52 px sát ngưỡng.<br>- Âm thanh 17/20: giọng sạch, đúng chữ (đếm âm tiết khớp theo cách đọc), cao độ trải 1,78 nửa cung (đồng đều hơn bản 1), −14 LUFS, 11 SFX đúng lúc. Trừ 3 vì chưa ai nghe bằng tai trước bản cuối (SpaceX 'xơ pây ích' cần chủ dự án xác nhận), tên nước ngoài vẫn đọc kiểu Việt hoá, không nhạc nên hơi khô.<br>- Nhịp độ 18/20: đoạn tĩnh dài nhất 3,9 s, thay đổi mỗi 2–4 s, câu ngắn tạo nhịp ('Sai!', 'Nghe như viễn tưởng?'). Trừ 2 vì 113 s hơi dài cho Shorts, phần rủi ro 79–101 s nhiều chữ.<br>- Hoàn thiện 18/20: mọi cổng đạt, phụ đề khớp 439/439 từ và không ngắt giữa cụm (luật mới có test), nhãn AI, nút THEO DÕI đúng lời CTA, không logo hãng. Trừ 2 vì nhãn nhỏ ở khung nhà máy điện và tản nhiệt.<br>Ba việc nên cải thiện nhất: (1) lấp phần dưới các khung sơ đồ bằng cảnh hoặc dời hình xuống giữa vùng an toàn; (2) tách đoạn so sánh điện thành hai nhịp (một câu một số) và tăng nhãn số lên 64 px; (3) cân nhắc rút còn khoảng 90 s bằng cách gộp phần va chạm và phản đối. |
