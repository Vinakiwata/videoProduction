# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** kien-khong-tac-duong
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-11-30T12:00:03+07:00 · **Chốt:** 2026-11-30T12:00:18+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:f9519582021f` |
| `09_mix/manifest.json` | `b2ff1798ca9ee8ed` |
| `01_script/script.yaml` | `f05b4501cc4158ab` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.0 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 113.700s, tiếng 113.700s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 19 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.8 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 19/19 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (433/433 từ, FIN-A08 đạt). Đoạn lặng S02-05 đúng 0,6 s; ảnh bìa S01-00 1 giây. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (25 khung hình + khung cuối). Mạch đi một chiều:<br>- móc: kẹt xe không lý do — kiến chen chúc mà gần như không tắc — 'bí mật ở luật chơi', bốn luật, luật cuối khó tin (0–17 s);<br>- cơ chế: thí nghiệm 22 xe đi đều vẫn tắc → chậm một nhịp nên phanh mạnh hơn → khuếch đại thành sóng ngược 15 km/h → tắc đường ma → không ai có lỗi (17–46 s);<br>- ba luật của kiến: chạy ở 80% mặt đường → không ích kỷ → tự chia 3 làn nhờ quy tắc rẽ, không cần chỉ huy → đông quá thì chờ = đèn điều tiết cao tốc (46–74 s);<br>- luật 4: lấp ổ gà bằng thân mình, vừa khít từng lỗ, thiếu vá mồi giảm 30% (74–87 s);<br>- bài học: nhường một chút cả đàn nhanh hơn → giữ khoảng cách, đừng phanh gấp, đừng chen làn → một xe chạy đều làm tan sóng → chọn luật nào? → kết (87–113,7 s).<br>Chỗ khó nhất là 28–41 s (vì sao cú phanh nhỏ thành sóng): đồng hồ bấm giờ + đèn phanh to dần + sóng chạy ngược giúp nắm ý. Vòng lặp 'luật cuối khó tin' và ý 'luật chơi, không phải trí khôn' đều được đóng. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 3,8 s (83,6–87,4 s, biểu đồ 30% đứng sau khi mọc) — không đoạn nào trong dải cảnh báo 4–8 s; FIN-A09 và RND-A04 đạt. Các đoạn ngắn hơn 3 s ở đường đua, cột xe, màn kết. Phần lớn video có dòng kiến, xe quay hoặc sóng chạy liên tục; cứ 2–4 s có cue mới hoặc chuyển cảnh. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: 'kẹt xe… không lý do?', '4 luật của kiến', 'Nhật Bản, 2008: 22 xe', 'đi đều 30 km/h', '… vẫn đứng khựng!', 'chậm một nhịp', 'sóng ngược: 15 km/h', '“tắc đường ma”', 'không ai có lỗi', 'cái tắc tự sinh ra', '25.000 kiến qua cầu', 'kiến: 80% vẫn chạy', '1. không ích kỷ', '2. tự chia 3 làn', '3. chờ khi đông', 'đèn điều tiết cao tốc', '4. lấp ổ gà bằng thân mình!', 'thiếu vá: mồi giảm 30%', 'giữ khoảng cách đều', 'bạn chọn luật nào?', 'Cảm ơn bạn đã xem!' đều đọc rõ. Nhỏ nhất là số trên thẻ nhỏ và biểu tượng dưới cột mật độ — vẫn nhận ra. Hai xe máy ở khung 'giữ khoảng cách đều' khá nhỏ. Tiếng: master −14,0 LUFS, đỉnh thực −2,0 dBFS, SFX thấp hơn giọng 13–31 dB khi có lời. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 113,7 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên sẽ kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 88/100.<br>- Nội dung 19/20: giải thích được cơ chế (phản ứng chậm một nhịp → khuếch đại → sóng ngược 15 ± 5 km/h), ý sâu 'không ai có lỗi, cái tắc tự sinh ra', quy tắc rẽ tạo làn không cần chỉ huy, đèn điều tiết, bài học nhường; 15 nguồn (eLife, CNRS, Proc. R. Soc. B qua Princeton, Animal Behaviour qua ĐH Bristol, IOP, FHWA…). Trừ 1 vì phần kiến chưa nói vì sao kiến 'không ích kỷ' (cả đàn chung gen/chung tổ) — có thể là một câu nữa.<br>- Hình ảnh 17/20: hình cụ thể cho từng ý (đường đua, đèn phanh to dần, sóng + bóng ma, kính lúp, ba làn, ổ gà, đèn điều tiết), dòng kiến chạy liên tục, Khỉ 3 lần, thẻ luật 1–4 làm sợi chỉ. Trừ 3 vì các khung sơ đồ trên nền xanh (đường đua, cột xe, biểu đồ, hai xe máy) còn trống phần dưới và hai xe máy hơi nhỏ.<br>- Âm thanh 17/20: giọng sạch, đúng chữ (đếm âm tiết 0,86–1,05), cao độ trải 1,07 nửa cung (đều nhất từ trước), −14 LUFS, 14 SFX đúng lúc. Trừ 3 vì chưa ai nghe bằng tai trước bản cuối, không nhạc nên hơi khô.<br>- Nhịp độ 17/20: đoạn tĩnh dài nhất 3,8 s, thay đổi mỗi 2–4 s, câu ngắn tạo nhịp. Trừ 3 vì 113,7 s dài cho Shorts (nhịp thở 0,6–0,9 s giữa 19 đoạn cộng thêm khoảng 11 s).<br>- Hoàn thiện 18/20: mọi cổng đạt, phụ đề khớp 433/433 từ và không ngắt giữa lượng từ (luật mới có test), nhãn AI, nút THEO DÕI đúng CTA, không logo hãng xe; đã sửa lỗi lớp trôi lặp tràn khung. Trừ 2 vì một dòng phụ đề chỉ có 'Kiến thì khác. / Thí nghiệm' và nhãn nhỏ dưới cột mật độ.<br>Ba việc nên cải thiện nhất: (1) rút còn khoảng 90 s bằng nhịp thở ngắn hơn (0,4 s) hoặc gộp câu; (2) lấp phần dưới các khung sơ đồ (đặt đường đua trên nền phố, phóng to hai xe máy); (3) thêm một câu vì sao kiến 'không ích kỷ' để luật 1 sâu hơn. |
