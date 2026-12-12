# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** ca-map-greenland
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-12T22:33:20+07:00 · **Chốt:** 2026-12-12T22:33:30+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:5e27f816345a` |
| `09_mix/manifest.json` | `f0f0b993aed60424` |
| `01_script/script.yaml` | `f3d13f47d5d94d1d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.9 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 79.133s, tiếng 79.133s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 17 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.1 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: phụ đề master trùng từng chữ với script.yaml (332/332 từ, FIN-A08 đạt). Lời vào từ 0,06 s. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết contact.png và mobile.png: móc 'sinh trước vua Quang Trung?' trên cá mập lớn ngay khung 0 → '150 tuổi mới trưởng thành' 3,2 s → câu hỏi chính 7,3 s → loại 2 cách sai: vòng (12,7–20,7 s), chiều dài (20,7 s) → thu hẹp: thứ không đổi, trong mắt (26,4–35,5 s) → lời giải: thuỷ tinh thể, hạt cacbon, thử bom, 3 con nhỏ, tính ngược (35,5–61,1 s) → 272 năm → quay về cá mập dưới băng 66,2 s → teaser chim → màn kết. Không khung trống hay rối. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity: đoạn tĩnh dài nhất 2,1 s (màn kết). Hai lần sửa: sơ đồ thử bom tĩnh 4,9 s (freezedetect ở render đầu) và mặt cắt mắt 5,5 s (QC lần đầu) → tăng chuyển động ở 06, dựng lại 07–10. freezedetect d=3: không đoạn nào. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png 400 px: mọi chữ trên tấm nền đọc rõ ('sinh trước vua Quang Trung?', 'Động vật kỳ lạ #7', '150 tuổi mới trưởng thành!', 'biết tuổi bằng cách nào?', 'không có vòng nào!', 'lõi thuỷ tinh thể', 'dấu của các vụ thử bom', 'chỉ 3 con nhỏ nhất có dấu', 'ít nhất 272 năm', 'THEO DÕI'); nhỏ nhất '1955' và nhãn loạt 48 px vẫn đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án bỏ từ 08/12/2026; chủ dự án tự gắn nhãn AI trên nền tảng. Khung cuối 79,1 s có logo, lời cảm ơn, nút THEO DÕI. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 88/100.<br>- Nội dung 19/20: 5 nguồn (Science 2016, Nature News, VIMS, National Geographic, Britannica); cấu trúc bí ẩn → loại 2 cách sai → lời giải chi tiết → quay lại câu móc; giữ độ chắc ('có thể', 'ít nhất 272'). Trừ 1: 'cộng với tốc độ lớn' giản lược mô hình hiệu chỉnh của nghiên cứu.<br>- Hình ảnh 18/20: cá mập theo bản duyệt, 10 cảnh + 5 sơ đồ xen kẽ, Khỉ 3 lần. Trừ 2: hàng 28 cá mập nhỏ trên điện thoại; sơ đồ tính ngược đơn giản.<br>- Âm thanh 18/20: −13,9 LUFS, SFX thấp hơn giọng ≥ 15 dB, phụ đề khớp 332/332 từ. Trừ 2: chưa có tai người nghe ngữ điệu.<br>- Nhịp độ 16/20: đổi hình mỗi 3–6 s, câu hỏi mới mỗi 4–8 s, tĩnh dài nhất 2,1 s. Trừ 4: 79 s dài; tên cơ chế ở 35,5 s (45% tổng, 49% phần nội dung trước teaser).<br>- Hoàn thiện 17/20: gói theo chuẩn kênh. Trừ 3: chim teaser vẽ đơn giản; khung đầu S01-02 chữ vào sau 0,3 s.<br>3 việc cải thiện: (1) giữ tên cơ chế sau 50% kể cả phần kết; (2) vẽ hàng cá mập to hơn hoặc ít con hơn; (3) gọt S04 để tổng ≤ 75 s. |
