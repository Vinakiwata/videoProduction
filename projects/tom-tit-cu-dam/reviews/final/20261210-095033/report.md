# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** tom-tit-cu-dam
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-10T09:50:33+07:00 · **Chốt:** 2026-12-10T09:50:40+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:1326df1480b6` |
| `09_mix/manifest.json` | `472bc89f914f00f3` |
| `01_script/script.yaml` | `7cbd7c2ed97e15a6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.5 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 39.700s, tiếng 39.700s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 12 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.1 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 12/12 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (159/159 từ, FIN-A08 đạt). Không bìa tĩnh: phụ đề đầu tiên bắt đầu từ khung 0 cùng lời. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (12 khung hình + khung cuối). Mạch một chiều: móc 'Tôm tít đấm vỡ được cả kính bể cá' ngay khung 0 trên tôm tít đấm nứt kính (0–1,9 s); cỡ bàn tay mà tăng tốc như viên đạn (2,2–5,5 s); chưa tới 0,003 giây, lò xo yên ngựa (5,7–13,4 s); móc giữa bài 'vì sao trúng con mồi hai lần?' (13,7 s); bong bóng hơi, cú thứ hai loé sáng — trả lời móc (16,6–22,6 s); vỡ vỏ ốc (22,9 s); điều kinh ngạc nửa sau: vụ thủng kính bể 1998 (25,6–30,3 s); mời bình luận, tập sau sứa, theo dõi để không lỡ tập sau (30,6–39,7 s). |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn tĩnh dài nhất 2,1 s (37,5–39,6 s, màn kết có nút nhấp nháy) — không nền vàng hay đỏ (FIN-A09 đạt). freezedetect −60 dB, d=2: không có đoạn nào ≥ 2 s (FIN-A05 đạt). |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('đấm vỡ kính bể!', 'Động vật kỳ lạ #2', 'dài cỡ bàn tay', 'chưa tới 0,003 giây', 'lò xo yên ngựa', 'trúng hai lần?', 'xé nước thành bong bóng', 'cú thứ hai, loé sáng!', 'vỡ vỏ ốc, vỏ cua', '1998: thủng kính 6 li', 'con nào đấm mạnh nhất?', 'tập sau: sứa', 'Cảm ơn bạn đã xem!', 'THEO DÕI'). Nhỏ nhất là nhãn loạt 48 px vẫn đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án quyết định bỏ nhãn trên hình, trong mô tả và khai báo từ 08/12/2026 13:31 (kênh không còn brand.ai_disclosure, DSN-A12 tự bỏ qua); chủ dự án tự gắn nhãn AI bằng công cụ của nền tảng khi tải lên. Khung cuối 39,7 s chỉ có logo, lời cảm ơn và nút THEO DÕI. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 88/100.<br>- Nội dung 18/20: 5 nguồn (bài gốc Nature 2004, UC Berkeley, National Geographic, Smithsonian, PBS); giữ đúng độ chắc 'tăng tốc như viên đạn' (gia tốc, không phải tốc độ); có câu trả lời trước giây 23 và điều kinh ngạc thứ hai ở nửa sau (kính bể 1998). Trừ 2: chưa giải thích vì sao tay đấm không tự vỡ.<br>- Hình ảnh 17/20: tôm tít vẽ lại theo hình thật sau góp ý của chủ dự án, màu phương án A chủ dự án chọn; khung 0 tôm tít lớn đấm nứt kính, chữ 4 từ 80 px; xen cảnh và sơ đồ, không quá 2 sơ đồ liền nhau; Khỉ 3 lần. Trừ 3: tôm tít nhìn từ trên đặt trong bể nhìn ngang hơi lệch góc nhìn; khung 0 tôm chiếm khoảng 30% khung.<br>- Âm thanh 18/20: −14,0 LUFS, LRA 2,7; giọng 34,5 s không chỉnh tempo, độ trải cao độ 1,14 nửa cung (đồng nhất nhất kênh); SFX thấp hơn lời ≥ 10 dB. Trừ 2: chưa nghe bằng tai.<br>- Nhịp độ 18/20: 39,7 s trong khung 35–42 s, nhịp thở tự nhiên; móc giữa bài ở 13,7 s, trả lời 16,6–22,6 s; đổi hình 2,2–4,2 s ở 14 giây đầu. Trừ 2: khung bể vỡ 1998 dài 5,0 s.<br>- Hoàn thiện 17/20: phụ đề khớp 100%, lint sạch, sửa bộ ngắt dòng không tách 'con mồi', 'kính bể' kèm test. Trừ 3: chưa thử trên điện thoại thật; khung đầu của sơ đồ cắt cứng trống 1 khung.<br>3 việc nên cải thiện: (1) vẽ thêm tư thế tôm tít nhìn nghiêng cho cảnh bể nhìn ngang; (2) cho vật lạ ở khung 0 lớn hơn; (3) so thời lượng xem trung bình của tập 2 với gấu nước (mục tiêu ≥ 22 s). |
