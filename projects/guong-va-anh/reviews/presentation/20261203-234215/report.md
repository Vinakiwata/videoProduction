# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** guong-va-anh
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-03T23:42:15+07:00 · **Chốt:** 2026-12-03T23:42:16+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:30bfc0999434` |
| `00_brief/brief.yaml` | `606db56dca7a7e1a` |
| `05_timeline/timeline.yaml` | `8be338fa87c0b1b6` |
| `02_design/storyboard.yaml` | `b4cf25d4c9673f39` |
| `06_animation/assets.yaml` | `641478e980d47487` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 35 khung hình, 3665 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 38 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 153 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 153 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 153 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 47 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (153 khung mốc chụp hai lượt xuôi rồi ngược, không lệch, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. S01: ảnh bìa đủ từ khung 0 (chữ, gương + ảnh, Khỉ, logo); gương 'khá ổn'; tấm ảnh 'hơi lạ'; gương + ảnh 'đâu là mặt thật?'; ba ô 1-2-3. S02: mũi tên lật trên gương; người giơ tay trước gương + nhãn; mặt cận với trục và hai nửa; bốn vòng khoanh rồi cắt sang mặt lật với vòng nhảy bên; tấm ảnh + mắt/máy ảnh. S03: gương + ảnh 'lật thôi, sao lạ?'; gương có trái tim; lịch; hai ảnh thật/lật, nhãn, dấu chọn + Khỉ ngạc nhiên, đường nối mắt/gương. S04: điện thoại; đầu nghiêng + 30 cm, tia; hai mặt + 30 cm / 1,5 m, thước đo; để xa rồi phóng to; xem trước rồi ảnh lưu lật. S05: bộ não; dãy mặt + nhãn, vòng chọn + Khỉ thích lắm; tấm ảnh 'không phải bạn xấu đi'; ba bạn. S06: lật ảnh; gương + ảnh + bình luận + Khỉ vui; màn kết. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 35 khung hình theo storyboard (crossfade khi đổi ý, cut khi cùng hình chỉ đổi lớp phủ). Khung chuyển cảnh mờ dần sạch trong contact.png; các cut nối cùng hình (S02-04 a→b mặt gương → mặt thật có chủ đích; S03-03-b → S03-05 hai tấm ảnh; S04-02 a→b, S04-03 a→b, S04-05 a→b, S05-02-b → S05-03 chỉ thêm lớp phủ và đổi chữ) không chớp ở chỗ nối. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026) và sẽ xem bản cuối. Người duyệt đối chiếu khung mốc với giọng thật (timeline + phụ đề): cắt sang tấm ảnh 3,37 s ở 'Nhưng nhìn tấm ảnh'; mũi tên lật 12,37 s; nhãn 'tay trái?' 16,17 s; trục 20,1 s ở 'không ai'; vòng khoanh 23,43 s ở 'Ngôi tóc'; mặt lật 26,13 s; trái tim 35,83 s; lịch 37,6 s; 'ảnh lật' 45,33 s; Khỉ ngạc nhiên 49,37 s ở 'bạn bè… chọn tấm thật'; tia 60,53 s; thước đo 67,67 s ở 'chân mũi trông rộng hơn'; ảnh lưu lật 79,43 s ở 'bấm chụp xong'; Khỉ thích lắm 99,87 s; ba bạn 104,77 s; Khỉ vui 116,0 s; màn kết 118,2 s. Sau render đầu RND-A04 bắt khung so mũi đứng 4,23 s — đã thêm chuyển động lớp ở cổng 06 (khuôn mặt, ảnh, điện thoại, lịch, dãy mặt nhún) và dựng lại trang; đo lại bằng freezedetect ở bản render mới. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: dấu tiếng Việt đủ ('gương: khá ổn', 'nhìn ảnh: hơi lạ, hơi lệch?', 'không ai đối xứng hoàn toàn', 'đổi bên hết!', 'người khác thấy chiều không lật', 'não thích cái quen', 'mình: ảnh lật / bạn bè: ảnh thật', 'tự chụp: gần 30 cm', 'gần ống kính thì to ra', '30 cm: mũi rộng hơn khoảng 30%', 'chụp xong: ảnh bị lật lại', '3. bạn nhớ sai mặt mình', 'phần đông chọn bản đẹp hơn', 'không phải bạn xấu đi'), ký hiệu ':', ',', '!', '?', '%', số '30 cm', '1,5 m', '1977', '2018', '2008' đúng font; không ô vuông; chữ hai dòng ngắt đúng storyboard; không chữ tràn tấm nền (vp.measure sạch). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S03-04 (bạn bè chọn ảnh thật), thích lắm S05-03 (não tô đẹp mặt mình), vui S06-02 (mời bình luận); ảnh bìa không tính. Màn kết có logo. PNG giữ tỉ lệ (≤ 281/512 px, logo 540/1024 px). Khỉ ở góc dưới phải, không che gương, ảnh, dấu chọn hay dãy mặt, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907 và trắng trên tấm nền xanh đậm). |
