# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** ao-giac-am-thanh
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-08T08:10:13+07:00 · **Chốt:** 2026-12-08T08:10:13+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:49e6ceb72ed5` |
| `00_brief/brief.yaml` | `152ee762582b93ce` |
| `05_timeline/timeline.yaml` | `288b5a7f084baf5b` |
| `02_design/storyboard.yaml` | `974eda37b75f0c9f` |
| `06_animation/assets.yaml` | `107c9208c8ba8707` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 17 khung hình, 1209 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 15 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 65 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 65 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 65 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 20 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc chụp hai lượt xuôi rồi ngược, không lệch, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. Khung 0 (0,00 s) đã đủ: bạn nhỏ đeo tai nghe cầm điện thoại, chữ móc 'não bạn sẽ nghe ra câu không có thật' — không có ảnh bìa tĩnh. Sau đó: cảnh gần hai tay giữ tai nghe (0,93 s); loa + 'bật tiếng lên!' (2,50 s); dấu hỏi + Khỉ thắc mắc (4,07 s); 'lượt 1' + cột sóng (5,13 s); thẻ 'Hôm nay trời đẹp quá' (6,93 s); 'lượt 2' + cột sóng (8,70 s); hai dải y nguyên + nhãn (10,30 s); thẻ 'Hôm nay tôi mệt quá' (14,03 s); 'lượt 3' (16,0 s); bịt tai + vòng sáng + Khỉ ngạc nhiên (17,6 s); 'câu thật:' + thẻ (21,03 s) + dấu tích (22,63 s); sóng rõ → chỉ còn nhịp (24,53 s); não lấp chỗ trống (28,07 s); bong bóng 'trời đẹp hay tôi mệt?' + Khỉ vui (32,6 s); màn kết (36,37 s). |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 17 khung hình theo storyboard: cắt cứng trong 10 giây đầu và giữa các lượt nghe (cùng phòng, cảnh rộng ↔ cảnh gần), crossfade khi đổi ý (sang sơ đồ, sang lời mời, màn kết). Khung chuyển cảnh mờ dần sạch trong contact.png (vd. 10,43 s, 13,97 s, 21,17 s, 24,67 s, 28,20 s, 32,73 s, 36,50 s). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026) và sẽ xem bản cuối. Người duyệt đối chiếu khung mốc với giọng thật (timeline + phụ đề): khung 0 có lời ngay; loa 2,50 s ở 'Bật tiếng lên'; dấu hỏi 4,07 s ở 'bạn nghe ra chữ gì'; ba lượt nghe 5,13 / 8,70 / 16,0 s đúng đoạn im (giọng nhiễu sẽ có ở bản mix), không phụ đề; thẻ câu bật đúng lúc 'đọc dòng chữ này' / 'đọc dòng này'; bịt tai 17,6 s ở 'Nếu bạn vừa nghe ra chữ tôi mệt'; dấu tích 22,63 s cùng giọng đọc câu thật; sơ đồ 24,53 s ở 'Đoạn âm này đã bị xoá'; não 28,07 s ở 'Não không chỉ nghe'; bong bóng 33,1 s ở 'Lần cuối bạn nghe ra'; màn kết 36,37 s. Đoạn tĩnh sẽ đo bằng freezedetect ở bản render (RND-A04). |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: dấu tiếng Việt đủ ('não bạn sẽ nghe ra câu không có thật', 'bật tiếng lên!', 'lượt 1/2/3', 'Hôm nay trời đẹp quá', 'Hôm nay tôi mệt quá', 'âm thanh y nguyên', 'não tự thêm vào', 'câu thật:', 'chỉ còn nhịp', 'não đoán, rồi lấp chỗ trống', 'lượt cuối, bạn nghe gì?', 'trời đẹp hay tôi mệt?', 'Cảm ơn bạn đã xem!'), ký hiệu ':', ',', '?', '!' đúng font; dấu hỏi 200 px; không ô vuông; chữ hai dòng ngắt đúng storyboard; không chữ tràn tấm nền (vp.measure sạch sau khi nới hộp dấu hỏi). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): thắc mắc S01-02 (thử thách), ngạc nhiên S03-03 (não tự thêm chữ), vui S05-01 (mời bình luận). Màn kết có logo. PNG giữ tỉ lệ (≤ 259/512 px, logo 540/1024 px). Khỉ ở cạnh phải, không che thẻ câu, cột sóng hay bong bóng, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907 và trắng trên tấm nền xanh đậm). |
