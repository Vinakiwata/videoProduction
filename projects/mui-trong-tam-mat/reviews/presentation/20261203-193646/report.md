# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** mui-trong-tam-mat
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-03T19:36:46+07:00 · **Chốt:** 2026-12-03T19:36:47+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:3849e2ab3ab5` |
| `00_brief/brief.yaml` | `829adf29dd670446` |
| `05_timeline/timeline.yaml` | `2ea1961f8cc49893` |
| `02_design/storyboard.yaml` | `abaaa2130ed21c81` |
| `06_animation/assets.yaml` | `8509466694261369` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 33 khung hình, 3839 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 30 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 157 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 157 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 157 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 37 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (157 khung mốc chụp hai lượt xuôi rồi ngược, không lệch, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. S01: ảnh bìa đủ từ khung 0; góc nhìn có vòng dấu hỏi; hai bóng mũi thoáng hiện; bạn nhỏ nhắm mắt. S02: mũi góc trái + Khỉ ngạc nhiên; mũi góc phải; tầm nhìn có lát cam; hai vòng góc dưới; hai bóng mũi; ba ô 1-2-3. S03: hai mắt nhìn từ trên; nhãn 'mắt phải thấy'/'mắt trái thấy' trên hai bóng; vùng che; ghép hai khung; một mắt vẫn mờ. S04: mặt nghiêng; hai ngón tay nhoè; mũi nhoè; ô 3. S05: bộ não; quả bóng; cảnh trượt; kính; mũi mờ dần; mặt cắt mắt; mạng mạch máu; vết mờ đặc. S06: hai bóng mũi; Khỉ thích lắm; bình luận + Khỉ vui; màn kết. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 33 khung hình: crossfade 27, cut 6, đúng storyboard. Khung chuyển cảnh mờ dần sạch trong contact.png; các cut nối cùng cảnh (S01-03→S01-04 bạn nhỏ, S02-04→S02-05 vòng góc dưới, S03-01 sơ đồ hai mắt → S03-03 qua S03-02 crossfade, S06-01→S06-02 hai bóng mũi) không chớp ở chỗ nối. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026) và sẽ xem bản cuối. Người duyệt đối chiếu khung mốc với giọng thật (timeline + phụ đề): vòng dấu hỏi 2,67 s ở 'chắn ngay giữa tầm mắt'; khối mũi 12,57 s cùng 'Thấy chưa?', Khỉ ngạc nhiên 14,53 s; mũi đổi bên 16,57 s cùng 'Đổi mắt đi'; hai vòng góc dưới 26,1 s; hai bóng mũi 29,57 s cùng 'hai cái bóng mũi'; nhãn 'mắt phải thấy' 42,3 s, 'mắt trái thấy' 43,57 s đúng lời; ngón tay tách đôi 64,83 s; quả bóng 79,93 s; bóng mạch máu 101,3 s cùng 'Lúc khám mắt'; vết mờ 106,27 s; Khỉ thích lắm 116,83 s ở 'Khỉ đã hứa rồi mà'; Khỉ vui 121,63 s. Render thử riêng đoạn mặt nghiêng (59,7–64,8 s): freezedetect −60 dB đoạn tĩnh dài nhất 1,77 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: dấu tiếng Việt đủ ('chắn giữa tầm mắt suốt đời', 'nhắm một mắt', 'khối mờ đó là mũi', 'mũi che 10 đến 15% tầm nhìn mỗi mắt', 'hai bóng mũi trong suốt', 'mắt này bị che, mắt kia thấy', 'ngón tay sát mũi: nhoè, tách đôi', 'não đoán trước bạn sắp thấy gì', 'khám mắt: bóng mạch máu hiện ra', 'Khỉ đã hứa rồi!'), ký hiệu ':', ',', '!', '?', '%' và số đúng font; không ô vuông; chữ hai dòng ngắt đúng storyboard; không chữ tràn tấm nền (vp.measure sạch). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S02-01 (thấy mũi), thích lắm S06-02 (trả lời hứa), vui S06-03 (mời bình luận); ảnh bìa không tính. Màn kết có logo. PNG giữ tỉ lệ (≤ 281/512 px, logo 540/1024 px). Khỉ ở góc dưới phải, không che khối mũi, bạn nhỏ hay bong bóng, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907 và trắng trên tấm nền xanh đậm). |
