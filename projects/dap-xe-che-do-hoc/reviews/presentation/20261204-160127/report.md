# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** dap-xe-che-do-hoc
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-04T16:01:27+07:00 · **Chốt:** 2026-12-04T16:01:28+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:6dfe49c2f782` |
| `00_brief/brief.yaml` | `9027007687afcab9` |
| `05_timeline/timeline.yaml` | `65238bdc972377cf` |
| `02_design/storyboard.yaml` | `513e2ba92a4a0710` |
| `06_animation/assets.yaml` | `10ebd36d0588feff` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 15 khung hình, 1694 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 19 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 69 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 69 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 69 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 31 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (69 khung mốc chụp hai lượt xuôi rồi ngược, không lệch, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. Khung 0 (0,00 s) đã đủ: bạn nhỏ đạp xe, bong bóng não, chữ móc — không có ảnh bìa tĩnh. Sau đó: não + công tắc 'khoa học đo được'; tim và chấm máu chạy lên não; tế bào + giọt BDNF rơi; nhánh nối; đồng hồ (kim quay giữa các mốc); hai cột + nhãn; hai thanh + nhãn, chấm chạy; dòng thời gian 4 tiếng + Khỉ ngạc nhiên; công thức; bạn nhỏ học + Khỉ ngầu; sáng/chiều + nhãn; đạp xe 'mỗi người một khác' (cây trôi giữa các mốc); bong bóng '20 phút' + Khỉ vui; màn kết. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 15 khung hình theo storyboard: crossfade khi đổi ý, cut ở khung móc → não bật công tắc và ở cặp tế bào S02-02 → S02-03 (chỉ thêm nhánh nối). Khung chuyển cảnh mờ dần sạch trong contact.png (vd. 6,53 s, 11,17 s, 20,17 s, 39,10 s, 45,30 s, 48,97 s); khung đầu S01-02 (2,77 s) trống trước lượt vào đầu tiên — đúng luật bộ dựng. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026) và sẽ xem bản cuối. Người duyệt đối chiếu khung mốc với giọng thật (timeline + phụ đề): khung 0 có lời ngay; não bật 2,77 s; tim 6,4 s ở 'Khi bạn đạp xe'; BDNF 11,03 s; nhánh nối 16,23 s ở 'kết nối thần kinh mới mọc ra'; đồng hồ 20,03 s; hai cột 22,43 s ở 'Sau đó các em tập trung'; hai thanh 25,73 s; Khỉ ngạc nhiên 32,77 s; công thức 36,0 s; bạn nhỏ học 38,97 s ở 'vẫn nói được'; sáng/chiều 41,77 s; '20 phút' 49,63 s, Khỉ vui 50,1 s ở 'Bình luận hai mươi phút'; màn kết 52,53 s. Đoạn tĩnh sẽ đo bằng freezedetect ở bản render (RND-A04). |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: dấu tiếng Việt đủ ('đạp xe 20 phút: não bật chế độ học', 'khoa học đo được', 'máu và ô xy lên não', 'BDNF: phân bón cho não', 'kết nối mới để ghi nhớ', 'tập trung hơn, đọc hiểu tốt hơn', 'học từ mới nhanh hơn 20%', 'đạp sau 4 tiếng: nhớ lâu hơn', 'sáng học, chiều đạp', 'mỗi người một khác', 'mai thử không?'), ký hiệu ':', ',', '?', '!', '%', số '20', '4' đúng font; không ô vuông; chữ hai dòng ngắt đúng storyboard; không chữ tràn tấm nền (vp.measure sạch). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S03-03 (đạp sau 4 tiếng), ngầu S04-01-b (công thức), vui S05-01 (mời bình luận). Màn kết có logo. PNG giữ tỉ lệ (≤ 281/512 px, logo 540/1024 px). Khỉ ở góc dưới (trái ở S03-03 để không che dấu tích, phải ở hai cảnh học bài), không che sơ đồ, sách hay bong bóng, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907 và trắng trên tấm nền xanh đậm). |
