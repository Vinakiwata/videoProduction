# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-11-29T15:08:04+07:00 · **Chốt:** 2026-11-29T15:08:18+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:a6f9119111bd` |
| `09_mix/manifest.json` | `b05a9e7cc45799d9` |
| `01_script/script.yaml` | `6bb041854d187688` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.6 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 117.367s, tiếng 117.366s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 23 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 4.4 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 23/23 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (447/447 từ, FIN-A08 đạt). Đoạn lặng S04-08 đúng 0,6 s như kịch bản. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (27 khung hình + khung cuối). Mạch đi một chiều, theo dàn ý chủ dự án gửi:<br>- đặt vấn đề: nặng gần 400 tấn, bằng hơn 300 ô tô, vậy mà bay được; cần lực 4 triệu N (0–15 s);<br>- ví dụ bàn tay ngoài cửa xe → cánh cong, chếch lên → bẻ dòng khí xuống, như mái chèo → lực nâng (15–39 s);<br>- chênh áp suất → gỡ hiểu lầm 'gặp nhau ở mép sau' → chỉ chênh 7% nhưng cánh 525 m² → đúng 4 triệu N → hai cách nhìn một lực (39–75 s);<br>- tốc độ: 30 vs 90 km/h, bình phương, chạy đà gần 300 km/h, cánh tà (75–96 s);<br>- động cơ chỉ đẩy, chưa tới 1/3 (96–107 s) → tóm lại → kết.<br>Chỗ dễ khựng nhất là 22 s: từ bàn tay sang mặt cắt cánh trừu tượng; lời 'Cánh máy bay làm đúng việc đó' và nhãn 'cánh cong, chếch lên' nối ngay. Phép tính 7% × 525 m² (66–70 s) dày số nhất, có hình cân bằng ngay sau đó. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn tĩnh dài nhất 4,4 s (46,4–50,8 s, khung hiểu lầm S04-02: chỉ có nét đứt mảnh trôi và dấu hỏi nhấp nháy, dưới ngưỡng đo 0,002), nằm trong dải cảnh báo 4–8 s (nền vàng), không đoạn > 8 s; FIN-A09 đạt. Các đoạn kế tiếp 3,7 s (S04-03) và 3,2 s (S06-01). Còn lại cứ 2–4 s có một thay đổi: cue mới, chuyển cảnh, hoặc hạt khí / bánh xe / gợn nước / vạch đường chạy liên tục. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: tiêu đề ba dòng, '400 tấn', 'bằng hơn 300 ô tô', 'tay nghiêng, bị đẩy lên', 'lực nâng', 'trên thấp, dưới cao', 'khí trên tới mép sau trước', '7% × 525 m²', 'gần 300 km/h', 'lực đẩy chưa tới 1/3', 'Cảm ơn bạn đã xem!' đều đọc rõ. Nhỏ nhất là 'hiểu lầm: / gặp nhau ở mép sau?' và '30 km/h / 90 km/h' (48 px): đọc được nhưng sát ngưỡng. Không có chữ vẽ sẵn trong SVG ngoài nút ĐĂNG KÝ (rõ). Tiếng: master −14,0 LUFS, đỉnh −1,6 dBFS, SFX thấp hơn giọng, loa ngoài nghe rõ lời. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 117,3 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (where: bottom_edge, DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên sẽ kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 87/100.<br>- Nội dung 19/20: theo dàn ý chủ dự án; mỗi ý có ví dụ đời thường (300 ô tô, bàn tay ngoài cửa xe, mái chèo) và số kiểm được (NASA Glenn: góc tấn, định luật III, thuyết sai 'thời gian đi bằng nhau', cánh tà; 101,3 kPa; lực đẩy động cơ). Phép tính 7% × 525 m² ≈ 4 triệu N khép lại bài toán mở ở 9 s. Trừ 1 vì vẫn đơn giản hoá: không giải thích vì sao khí trên chạy nhanh hơn, chỉ bác bỏ cách giải thích sai.<br>- Hình ảnh 17/20: 4 cảnh thật (sân bay, phố, sông, trời), ví dụ ô tô có bánh quay và gió đập tay, hiểu lầm/thực tế dựng trên cùng hình học cánh, Khỉ 3 lần. Trừ 3 vì khối 300 ô tô nhỏ (mỗi xe ~30 px, cảm quy mô hơn là đếm được), nhiều khung sơ đồ nền xanh đậm khá trống, khung hiểu lầm nét đứt mảnh.<br>- Âm thanh 16/20: giọng AI sạch, đồng nhất (lệch cao độ 1,47 nửa cung), −14 LUFS, 9 SFX đúng lúc. Trừ 4 vì SFX tổng hợp đơn giản, không nhạc nên khô; CTA đọc nhanh (5,14 âm tiết/s).<br>- Nhịp độ 17/20: whoosh móc ở khung 0, so sánh ô tô ngay 3–4 s, nghỉ 0,6–0,9 s sau ý lớn. Trừ 3 vì đoạn tĩnh 4,4 s ở khung hiểu lầm và video 117 s khá dài với Shorts.<br>- Hoàn thiện 18/20: vùng an toàn 3 nền tảng, phụ đề ngắt theo hơi thật và không cắt giữa từ (thêm luật 'sức nặng', 'không phải'), nhãn AI, master trùng byte bản mix. Trừ 2 vì chưa có ảnh bìa và chữ đăng (Tool 11).<br>3 việc nên cải thiện nhất: (1) khung hiểu lầm cho chấm khí chạy thật dọc hai đường và 'chờ nhau' ở mép sau, để có chuyển động mang nghĩa thay vì nét đứt trôi; (2) thêm chi tiết phụ cho các khung sơ đồ nền xanh đậm; (3) nâng mức SFX hoặc thêm nhạc rất nhẹ (chủ dự án quyết). |
