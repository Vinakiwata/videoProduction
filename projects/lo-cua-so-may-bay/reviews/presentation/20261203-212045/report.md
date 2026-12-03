# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** lo-cua-so-may-bay
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-03T21:20:45+07:00 · **Chốt:** 2026-12-03T21:20:47+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:1d0db1827281` |
| `00_brief/brief.yaml` | `d9ee2f401179c597` |
| `05_timeline/timeline.yaml` | `f2368583fdb05a3b` |
| `02_design/storyboard.yaml` | `eab53c9a6374e831` |
| `06_animation/assets.yaml` | `fd24bc605fecb020` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 31 khung hình, 3630 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 28 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 135 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 135 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 135 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 36 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (135 khung mốc chụp hai lượt xuôi rồi ngược, không lệch, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. S01: ảnh bìa đủ từ khung 0 (chữ, kính lúp, Khỉ, logo); cửa sổ cận có vòng khoanh lỗ; máy bay giữa trời 'cao 10 km mà cửa sổ thủng?'; quay lại cửa sổ 'nhưng nó giữ bạn an toàn'. S02: bầu trời loãng; núi + nhãn 2.400 m cạnh đỉnh; mặt cắt thân máy bay; tờ A4 + Khỉ ngạc nhiên; chu kỳ bay có chấm chạy; ô cửa vuông nứt góc (2 khung); bo tròn và hai cột (2 khung); 'chìa khoá!' với vòng khoanh lỗ. S03: ba lớp với nhãn khoang/ngoài trời; lần lượt sáng lớp trong, lớp ngoài, lớp giữa (vòng cam ở lỗ), dấu hỏi. S04: khe khí có chấm chạy qua lỗ, mũi tên bằng nhau; lực dồn lớp ngoài; khiên + Khỉ thích lắm; lớp ngoài nứt, 'gánh thay'; 'an toàn/hỏng trước'; kính mờ sương. S05: 'không phải lỗi!'; khiên 'khoan có chủ đích'; bạn nhỏ chỉ vào lỗ; bình luận + Khỉ vui; màn kết. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 31 khung hình: crossfade 21, cut 10, đúng storyboard. Khung chuyển cảnh mờ dần sạch trong contact.png; các cut nối cùng hình (S02-05 a→b ô cửa vuông, S02-06 a→b bo tròn, S03-01→S03-05 và S04-01→S04-03, S04-05→S04-06 mặt cắt ba lớp) chỉ đổi lớp phủ và chữ, không chớp ở chỗ nối. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026) và sẽ xem bản cuối. Người duyệt đối chiếu khung mốc với giọng thật (timeline + phụ đề): vòng khoanh lỗ 4,6 s ở 'một lỗ thủng nhỏ xíu'; 'nhưng nó giữ bạn an toàn' 10,27 s; nhãn 2.400 m 23,03 s; Khỉ ngạc nhiên 31,27 s ở 'hơn ba trăm ki lô gam'; '1954: máy bay Comet' 36,27 s; nhãn lớp trong 55,17 s, lớp ngoài 59,5 s, lớp giữa 62,63 s đúng câu; dấu hỏi 66,83 s; khiên 81,83 s, Khỉ thích lắm 83,33 s; 'gánh thay' 87,73 s; 'không phải lỗi!' 101,6 s; khiên 103,33 s ở 'Người ta khoan nó'; bạn nhỏ 108,5 s ở 'Lần tới bay'; Khỉ vui 114,53 s; màn kết 117,0 s. Đoạn tĩnh sẽ đo bằng freezedetect ở bản render (RND-A04). |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: dấu tiếng Việt đủ ('nhìn sát mép dưới: một lỗ thủng nhỏ', 'ngoài kia: không khí loãng, không thở nổi', 'mỗi ô cỡ tờ A4: hơn 300 kg', 'lặp lại mỗi chuyến bay', 'nứt từ góc ô cửa vuông', 'một phần hỏng: vẫn còn dự phòng', 'lớp giữa cũng chắc: lỗ nằm ở đây', 'lỗ nối khe với khoang: hai bên bằng nhau', 'khoan có chủ đích: hỏng cũng có kế hoạch'), ký hiệu ':', ',', '!', '?', số '2.400 m', '300 kg', '1954', 'A4' đúng font; không ô vuông; chữ hai dòng ngắt đúng storyboard; không chữ tràn tấm nền (vp.measure sạch). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S02-03-b (hơn 300 kg), thích lắm S04-04 (khiên dự phòng), vui S05-03 (mời bình luận); ảnh bìa không tính. Màn kết có logo. PNG giữ tỉ lệ (≤ 281/512 px, logo 540/1024 px). Khỉ ở góc dưới phải, không che sơ đồ, cửa sổ hay bong bóng (sơ đồ đi kèm Khỉ dùng ô nhỏ), luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907 và trắng trên tấm nền xanh đậm). |
