# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** mau-sac-bien-mat
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-03T17:09:03+07:00 · **Chốt:** 2026-12-03T17:09:26+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:d8b3862a1b40` |
| `09_mix/manifest.json` | `9b6bbb9998f712c6` |
| `01_script/script.yaml` | `41870d76a335247d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.4 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 105.467s, tiếng 105.466s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 24 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 4.5 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 24/24 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (351/351 từ, FIN-A08 đạt). Ảnh bìa S01-00 1 giây; bốn khoảng lặng phép thử (4,4 / 4,1 / 3,2 / 4,3 s) không phụ đề ngoài lời đếm. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (29 khung hình + khung cuối). Mạch đi một chiều: móc — lời hứa màu biến mất, mời thử (0–8,6 s); phép thử — lời dặn, đếm 20 / 15 / 10 / 5 giây đúng đồng hồ, chớp mắt (8,6–35,6 s); lộ kết quả — màn xám, hình không đổi, chưa thấy thì cầm gần (35,6–49,9 s); vì sao — Troxler 1804, thần kinh thích thay đổi, mẩu giấy, thôi báo, mắt rung nhẹ, xê dịch đánh thức, mờ ở rìa không đổi gì, não lấp, thí nghiệm hình đứng yên (49,9–90,4 s); kết — chớp mắt màu quay lại, mắt chuyển động mới thấy, câu hỏi bình luận, màn kết (90,4–105,5 s). Không khung trống giữa khung hình, không chữ đè nhau. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 4,5 s (sách cổ 50,7–55,2 s), kế đến 4,2 s (lời dặn có mũi tên 8,7–12,9 s) và 4,0 s (cánh tay có mẩu giấy 59,3–63,3 s) — nền vàng 4–8 s, không đoạn nào > 8 s (FIN-A09 đạt). RND-A04 (freezedetect) đạt, dài nhất 3,23 s ở bản xám (cánh tay vẽ lại có mẩu giấy nhấp nhẹ, không còn đứng hình). Phép thử 13–33 s không bị coi là tĩnh nhờ kim viền xanh đậm (hai lần render trước bị chặn, đã sửa và đo bằng render thử). Ba đoạn vàng là chỗ nên tăng chuyển động ở video sau. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('nhìn 20 giây, màu biến mất', 'thử ngay!', 'nhìn chấm đen', '20 giây'…'5 giây', 'chớp mắt!', 'màu nhạt dần, còn màn xám', 'có thể bạn đã thấy', 'màu mất trong đầu bạn', 'hình không đổi 1 điểm ảnh', 'chưa thấy? cầm gần hơn', 'hiệu ứng Troxler, 1804', 'thần kinh thích thay đổi', 'mẩu giấy: lát sau quên mất', 'không đổi: thôi báo', 'mắt luôn rung nhẹ', 'xê dịch: đánh thức', 'sắc nét' / 'mờ, ở rìa', 'não lấp bằng màu xung quanh', 'hình đứng yên trên mắt: biến mất', 'chớp mắt: màu quay lại', 'mắt chuyển động mới thấy', 'màu mất sau mấy giây?', 'Cảm ơn bạn đã xem!'). Nhỏ nhất: nhãn 48 px 'sắc nét', 'mờ, ở rìa' — đọc được. Chấm nhìn và kim rõ ở 400 px. Tiếng: master −13,9 LUFS, đỉnh thực −1,4 dBFS, LRA 6,4 LU (khoảng lặng phép thử); SFX thấp hơn giọng khi trùng lời (MIX-A08 đạt). |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 105,4 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 87/100.<br>- Nội dung 18/20: thực hiện đúng tiêu đề bằng phép thử 20 giây ngay trong video, rồi giải thích đủ chuỗi nguyên nhân (thích nghi, mắt rung nhẹ, rìa + hình mờ, não lấp, thí nghiệm hình đứng yên); 7 nguồn, 3 bài bình duyệt; trung thực rằng không phải ai cũng thấy. Trừ 2: trên màn hình điện thoại hiệu ứng có thể yếu, người xem không thấy màu mất sẽ bớt bất ngờ; chưa giải thích vì sao vùng giữa (gần chấm) ít mờ hơn.<br>- Hình ảnh 17/20: hình thử mịn, đúng điều kiện hiệu ứng; bản xám và màu quay lại khép vòng; sơ đồ cạnh sắc / mờ trực quan; Khỉ 3 lần. Trừ 3: các khung sơ đồ còn trống phần dưới; tế bào thần kinh nhỏ; kim đếm giây phải khá lớn để qua kiểm đứng hình, hơi chiếm chỗ quanh chấm.<br>- Âm thanh 17/20: giọng Xuân Vĩnh, −13,9 LUFS, 7 SFX đúng sự kiện, phép thử lặng sạch. Trừ 3: chỉ kiểm bằng đo; câu 'Giờ chớp mắt' cao hơn các câu khác khoảng 3 nửa cung; tên 'trốc xơ lơ' cần chủ dự án nghe lại.<br>- Nhịp độ 17/20: 105,5 s gần mục tiêu 100 s, lời đếm khớp đồng hồ. Trừ 3: ba đoạn ít chuyển động 4,0–4,5 s (sách cổ, lời dặn, cánh tay).<br>- Hoàn thiện 18/20: lint mọi công đoạn sạch, phụ đề khớp từng chữ, nhãn AI có mặt. Trừ 2: phải render lại hai lần vì kim đếm giây, và một lần nữa vì cánh tay vẽ phi thực tế (chủ dự án bắt lỗi, đã vẽ lại).<br>Ba việc nên cải thiện nhất: (1) thêm chuyển động có nghĩa cho sách cổ, lời dặn và cánh tay để không còn đoạn vàng; (2) lấp phần dưới các khung sơ đồ; (3) đo freezedetect bằng render thử ngay từ lúc vẽ lớp phủ phép thử, không đợi render toàn bộ. |
