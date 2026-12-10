# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** ech-dong-bang
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-10T16:26:33+07:00 · **Chốt:** 2026-12-10T16:26:53+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:f7e2fb73ea5d` |
| `09_mix/manifest.json` | `04edc366f0e7f80c` |
| `01_script/script.yaml` | `0cc8cbca95656e8d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.4 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 107.200s, tiếng 107.200s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 31 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.4 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 31/31 mục; phụ đề master trùng từng chữ với 01_script/script.yaml (443/443 từ, FIN-A08 đạt). Không bìa tĩnh: phụ đề đầu tiên bắt đầu từ khung 0 cùng lời. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (31 khung hình + khung cuối). Mạch một chiều: móc 'Có loài ếch đóng băng cả mùa đông rồi sống lại' trên con ếch đông cứng ngay khung 0, leo thang bằng hình ếch tan băng nhảy đi ở 2,4 s; ếch gỗ Alaska, âm 45 °C, ếch thường dưới đáy hồ, ếch gỗ dưới lá (6,5–19,9 s) → câu hỏi 1 ở 20,0 s, trả lời 22,2 s: băng len vào, quanh cơ quan, mắt trắng, tim chậm rồi ngừng (22,2–40,2 s) → câu hỏi 2 ở 40,3 s, trả lời 42,2 s: gan tiết đường, chống đông, băng chỉ ngoài tế bào, đường gấp 100 lần (42,2–60,3 s) → câu hỏi 3 ở 60,4 s: 7 tháng, âm 34 °C, tan–đông tích đường, tim não im lặng, 60% thành băng (62,3–81,6 s) → câu hỏi 4 ở 81,7 s: tan từ trong ra, chưa ai biết vì sao tim đập lại, đẻ trứng sớm (83,9–96,0 s); mời bình luận, teaser hà mã, theo dõi (96,1–107,2 s). |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn tĩnh dài nhất 3,4 s — không nền vàng hay đỏ (FIN-A09 đạt). Lần dựng trước có 5,3 s ở 31,9–37,2 s (sơ đồ nhịp tim chậm) → đã cho tim đập phồng–xẹp và đường nhịp nhấp nháy ở 06, dựng lại 07–10. freezedetect n=0,002 d=3 trên bản render: không có đoạn nào. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('đóng băng rồi sống lại!', 'Động vật kỳ lạ #5', 'tim ngừng nhiều tháng', 'ếch gỗ ở Alaska', 'âm 45 °C', 'chết cóng?', 'băng len từ ngoài vào', 'mắt trắng đục', 'vì sao?', 'gan tiết đường', 'đường máu gấp 100 lần', 'tới 7 tháng', '60% thành băng', 'tim, não, rồi tới chân', 'ngày sinh nhật!', 'tập sau: hà mã', 'Cảm ơn bạn đã xem!', 'THEO DÕI'). Nhỏ nhất là nhãn 48 px vẫn đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án quyết định bỏ nhãn trên hình, trong mô tả và khai báo từ 08/12/2026 (kênh không còn brand.ai_disclosure, DSN-A12 tự bỏ qua); chủ dự án tự gắn nhãn AI bằng công cụ của nền tảng khi tải lên. Khung cuối 107,2 s chỉ có logo, lời cảm ơn và nút THEO DÕI. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 90/100.<br>- Nội dung 19/20: 5 nguồn (Cục Công viên Quốc gia Mỹ, nghiên cứu Đại học Alaska Fairbanks 2014, Audubon, National Geographic, PBS NOVA); hiện tượng đã được xác nhận, không tranh cãi; giải thích đủ sâu (băng ngoài tế bào, đường trong tế bào) và giữ đúng độ chắc ('khoảng', 'tới', 'chưa biết'). Trừ 1: nhiệt độ là số đổi từ độ F, làm tròn.<br>- Hình ảnh 18/20: ếch vẽ theo bản chủ dự án xem (sửa chân hai lần cho tự nhiên), 18 cảnh và 6 sơ đồ, không quá 2 sơ đồ liền nhau, Khỉ 3 lần không che con ếch. Trừ 2: mặt cắt cơ thể và nhiệt kế còn đơn giản.<br>- Âm thanh 18/20: −14,0 LUFS, SFX thấp hơn giọng ≥ 18 dB, cao độ giọng trải 1,78 nửa cung. Trừ 2: chưa có người nghe trực tiếp.<br>- Nhịp độ 18/20: 107,2 s trong khung 90–120 s; bằng chứng hình ngay giây 2,4 (bài học đường cong giữ chân video mây); bốn câu hỏi móc ở 20,0 / 40,3 / 60,4 / 81,7 s (cách đều ~20 s); đổi hình trung bình 3,5 s. Trừ 2: cụm 42–60 s nhiều chi tiết sinh học liên tiếp.<br>- Hoàn thiện 17/20: phụ đề khớp 443/443 từ, thêm luật không ngắt 'âm / số' và 'số / tháng' (kèm test), màn kết đủ. Trừ 3: vài dòng phụ đề còn ngắt 'không / bị', 'chưa / biết'.<br>Ba việc nên cải thiện: (1) đo đường cong giữ chân để xem bằng chứng hình ở giây 2–6 có giảm mất người xem không; (2) xen một ví dụ đời thường trong cụm sinh học dài; (3) tiếp tục bổ sung bộ không ngắt dòng. |
