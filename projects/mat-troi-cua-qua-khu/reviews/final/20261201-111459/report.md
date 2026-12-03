# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** mat-troi-cua-qua-khu
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-01T11:14:59+07:00 · **Chốt:** 2026-12-01T11:15:16+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:0a31e086d95a` |
| `09_mix/manifest.json` | `81ffb559a4a47ea4` |
| `01_script/script.yaml` | `6206ea6100c9d2f6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.3 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 119.200s, tiếng 119.200s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 30 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 4.3 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 30/30 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (473/473 từ, FIN-A08 đạt). Ảnh bìa S01-00 1 giây. Không câu thiếu, thừa hay khác chữ; câu S02-02 là bản đã sửa theo chủ dự án ('đủ chạy quanh Trái Đất bảy vòng rưỡi'). |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (31 khung hình + khung cuối). Mạch đi một chiều: móc — chưa từng thấy Mặt Trời hiện tại, Mặt Trời của 8 phút trước, hơi ấm hàng chục nghìn năm (0–10 s); tám phút — 150 triệu km, 300.000 km/giây, bảy vòng rưỡi, phép chia 8 phút 20 giây, Mặt Trời biến mất vẫn sáng và vẫn quay, lực hút cùng tốc độ, LIGO 2017 (10–37 s); năng lượng cũ — chặng cuối, lõi 15 triệu độ, đi lòng vòng, đám đông, 2 giây vs 170.000 năm, cũ hơn chữ viết (37–65 s); hạt ma — có cách nào, neutrino xuyên qua, 100 tỉ hạt qua móng tay, Borexino 2014, hôm nay = 100.000 năm trước (65–92 s); hoàng hôn — đã lặn, khúc xạ, đừng nhìn thẳng (92–110 s); kết — nhìn về quá khứ, câu hỏi Mặt Trăng, màn kết (110–119,2 s). Không khung trống giữa khung hình, không chữ đè nhau. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 4,3 s (45,0–49,3 s, mặt cắt có đường zíc zắc — chỉ chấm vàng nhỏ chạy chậm và lõi nhấp nháy), kế đến 4,1 s (39,7–43,8 s 'lõi: 15 triệu độ'), 3,7 s (94,3–98,0 s hoàng hôn trước vòng Mặt Trời thật), 3,5 s (26,6–30,1 s quỹ đạo). Hai đoạn trong dải cảnh báo 4–8 s, không đoạn nào quá 8 s; FIN-A09 và RND-A04 đạt (khung khúc xạ đã thêm chuyển động sau lần render đầu). |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('chưa từng thấy', '8 phút trước', 'hơi ấm: hàng chục nghìn năm', '150 triệu km', '300.000 km mỗi giây', '150 triệu km ÷ 300.000 km/giây', '= 8 phút 20 giây', 'biến mất: vẫn sáng 8 phút', 'vẫn quay thêm 8 phút', 'lực hút: tốc độ ánh sáng', 'LIGO, 2017', 'về gần như cùng lúc', 'chặng cuối', 'lõi: 15 triệu độ', 'chưa tới 1 mm đã va', 'chen giữa đám đông', 'đi thẳng: 2 giây', 'vòng: 170.000 năm', 'cũ hơn cả chữ viết', 'có cách nào?', 'hạt ma: neutrino', 'xuyên qua mọi thứ', 'vài giây + 8 phút', '100 tỉ hạt qua móng tay', 'Borexino, Nature 2014', 'sâu dưới lòng núi, Ý', 'hôm nay = 100.000 năm trước', 'lúc hoàng hôn', 'thật ra đã lặn', 'không khí bẻ cong, nâng hình lên', 'đừng nhìn thẳng Mặt Trời', 'nhìn về quá khứ', 'Mặt Trăng: bao lâu trước?', 'Cảm ơn bạn đã xem!'). Nhỏ nhất: nhãn 48 px '170.000 năm trước', 'chữ viết: 5.200 năm', 'trước'/'hôm nay' — vẫn đọc được. Bạn nhỏ đọc rõ mặt (mắt, má hồng) ở 400 px. Tiếng: master −14,0 LUFS, đỉnh thực −1,3 dBTP, LRA 3,6 LU; SFX thấp hơn giọng 13–30 dB khi trùng lời (MIX-A08 đạt). |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 119,2 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên sẽ kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 88/100.<br>- Nội dung 19/20: 4 lớp, mỗi lớp có dẫn chứng (Smithsonian, NASA, LIGO 2017, Mitalas & Sills 1992, Borexino Nature 2014, Đài Thiên văn Hồng Kông), 17 nguồn; có phép tính khép bài toán (150 triệu ÷ 300.000 = 500 giây), ví dụ cầm nắm được (bảy vòng Trái Đất, chen sân vận động, móng tay), điều bất ngờ (Trái Đất vẫn quay quanh Mặt Trời đã mất; hơi ấm cũ hơn chữ viết; hoàng hôn là Mặt Trời đã lặn), nhắc an toàn; đã bỏ 'nhanh nhất vũ trụ' theo chủ dự án. Trừ 1: câu hỏi Mặt Trăng chưa có đáp án trong video (để mời bình luận).<br>- Hình ảnh 17/20: 8 cảnh thật, bạn nhỏ dễ thương xuyên suốt, sơ đồ to rõ, chấm chuyển động mang nghĩa (ánh sáng, neutrino, đi lòng vòng), Khỉ 3 lần. Trừ 3: 9 khung mặt cắt Mặt Trời trên nền xanh trơn còn trống phần dưới (y 68–76 %); chấm hạt nhỏ trên điện thoại.<br>- Âm thanh 17/20: giọng Xuân Vĩnh đồng đều (độ lệch cao độ 1,2 nửa cung), −14 LUFS, SFX đúng sự kiện. Trừ 3: chỉ kiểm bằng đo; S02-01 và S05-04 đếm âm tiết thấp (0,79/0,76) — cần chủ dự án nghe lại.<br>- Nhịp độ 17/20: 119,2 s (rút khoảng thở còn 0,45 s), cứ 2–4 s có thay đổi. Trừ 3: hai đoạn 4,1–4,3 s ít chuyển động (lõi, zíc zắc) và tổng dài hơn mục tiêu 110 s khoảng 8 %.<br>- Hoàn thiện 18/20: phụ đề khớp 100% (sửa 4 cụm ngắt bằng luật mới có test), chữ xuống dòng sửa sau khi soi render, nhãn AI, màn kết, 1080×1920. Trừ 2: một số chữ vào sớm hơn lời 1–1,6 s ('= 8 phút 20 giây', 'xuyên qua mọi thứ').<br>Ba việc nên cải thiện: (1) thêm nền cảnh (phòng thí nghiệm, bầu trời) hoặc phóng to mặt cắt cho các khung sơ đồ; (2) chấm chuyển động to hơn, rõ hơn cho điện thoại và cho khung lõi/zíc zắc chuyển động mạnh hơn; (3) chủ dự án nghe kiểm S02-01, S05-04. |
