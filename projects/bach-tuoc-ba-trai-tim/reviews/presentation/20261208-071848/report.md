# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** bach-tuoc-ba-trai-tim
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-08T07:18:48+07:00 · **Chốt:** 2026-12-08T07:18:49+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:d64030ec19ea` |
| `00_brief/brief.yaml` | `c0fe847b84e940ee` |
| `05_timeline/timeline.yaml` | `ba1e06f24944ae27` |
| `02_design/storyboard.yaml` | `f93c93c88948485e` |
| `06_animation/assets.yaml` | `5e43a143c376bf46` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 13 khung hình, 1514 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 20 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 61 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 61 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 61 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 35 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc chụp hai lượt xuôi rồi ngược, không lệch, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. Khung 0 (0,00 s) đã đủ: bạch tuộc đang bơi, ba tim vàng, chữ móc 'bạch tuộc: 3 tim, máu xanh' — không có ảnh bìa tĩnh. Sau đó: tim lớn hoá dấu hỏi '1 tim ngừng khi bơi?'; hai tim mang + nhãn 'mang', 'tim mang', chấm máu chạy qua mang; tim lớn + chấm xanh ra tám tay; tim người 4 ngăn / ba tim + nhãn; bạch tuộc phun nước, mũi tên ép; nhịp tim phẳng trên bạch tuộc bò + Khỉ ngạc nhiên; giọt 'Cu'; hồng cầu 'Fe'; hai ống nghiệm + nhãn + Khỉ đọc sách; biển sâu + nhiệt kế; bong bóng '3? 8? 100?' + Khỉ vui; màn kết. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 13 khung hình theo storyboard: cut ở khung móc → tim có dấu hỏi (cùng cảnh, chỉ đổi lớp tim), crossfade ở mọi lần đổi ý. Khung chuyển cảnh mờ dần sạch trong contact.png (vd. 6,13 s, 9,80 s, 13,87 s, 18,60 s, 23,57 s, 28,77 s, 37,17 s, 42,23 s, 46,73 s); khung đầu S01-02 (2,70 s) giữ cảnh chung, chữ vào ngay. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026) và sẽ xem bản cuối. Người duyệt đối chiếu khung mốc với giọng thật (timeline + phụ đề): khung 0 có lời ngay (0,06 s); tim có dấu hỏi 2,7 s ở 'Lạ hơn nữa'; hai tim mang 6,0 s ở 'Hai tim nhỏ'; tim lớn 9,67 s ở 'Máu ra khỏi mang'; so sánh 13,73 s ở 'Tim người có bốn ngăn'; phun nước 18,47 s ở 'Khi bơi'; nhịp tim + bò 23,43 s ở 'Tim lớn ngừng đập', Khỉ 23,97 s; Cu 26,93 s ở 'nhờ đồng'; Fe 28,63–29,5 s ở 'bằng sắt'; ống nghiệm 31,97 s, nhãn 33,37/34,3 s ở 'gặp ô xy' / 'thiếu ô xy'; biển lạnh 37,03 s; bong bóng 42,7 s, Khỉ vui 43,7 s ở 'Bình luận một con số'; màn kết 46,6 s. Đoạn tĩnh sẽ đo bằng freezedetect ở bản render (RND-A04). |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: dấu tiếng Việt đủ ('bạch tuộc: 3 tim, máu xanh', '1 tim ngừng khi bơi?', '2 tim mang: lấy ô xy', 'tim lớn: bơm khắp cơ thể', 'chia việc cho 3 tim', 'người: 4 ngăn', 'phun nước: áp lực tăng', 'tim ngừng, nên thích bò', 'đồng', 'người: sắt, máu đỏ', 'chất chứa đồng', 'thiếu ô xy', 'hợp biển lạnh, ít ô xy', 'bạn muốn mấy trái tim?', 'Cảm ơn bạn đã xem!'), ký hiệu ':', ',', '?', '!', số '1', '2', '3', '4', '8', '100' đúng font; Cu và Fe 120 px; không ô vuông; chữ hai dòng ngắt đúng storyboard; không chữ tràn tấm nền (vp.measure sạch sau khi rút gọn chữ móc). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S03-02 (tim ngừng), đọc sách S04-03 (chất chứa đồng), vui S05-01 (mời bình luận). Màn kết có logo. PNG giữ tỉ lệ (≤ 259/512 px, logo 540/1024 px). Khỉ ở góc phải, không che sơ đồ, ống nghiệm, bong bóng hay mắt bạch tuộc, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907 và trắng trên tấm nền xanh đậm). |
