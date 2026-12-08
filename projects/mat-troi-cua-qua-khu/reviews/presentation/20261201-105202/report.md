# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** mat-troi-cua-qua-khu
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-01T10:52:02+07:00 · **Chốt:** 2026-12-01T10:52:03+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:d0bc6fadf890` |
| `00_brief/brief.yaml` | `0345d6d52eac3fc5` |
| `05_timeline/timeline.yaml` | `b0559f711c7916df` |
| `02_design/storyboard.yaml` | `83b093eaa4f60a20` |
| `06_animation/assets.yaml` | `e6709ad0d51b048a` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 31 khung hình, 3576 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 33 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 131 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 131 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 131 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 41 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (131 khung mốc chụp hai lượt xuôi rồi ngược, không lệch — determinism mismatch rỗng) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. S01: ảnh bìa đủ từ khung 0; đồi chiều + 'chưa từng thấy'; đồng hồ quay ngược '8 phút trước'; 'hơi ấm' + Khỉ ngạc nhiên. S02: vũ trụ '150 triệu km' → chuỗi sáng → phép chia + '= 8 phút 20 giây'; Mặt Trời tắt còn vòng nét đứt, chuỗi sáng vẫn chạy; quỹ đạo; sóng lan; LIGO 2017. S03: mặt cắt 'chặng cuối', 'lõi: 15 triệu độ', zíc zắc; đám đông; đi thẳng/lòng vòng; trục thời gian. S04: dấu hỏi; hạt ma; tia neutrino; chuỗi neutrino; bàn tay; núi Borexino; hai cột + nhãn + Khỉ thích lắm. S05: hoàng hôn; vòng Mặt Trời thật; khúc xạ; mắt gạch chéo. S06: trời đêm; bình luận + Khỉ vui; màn kết logo, nút, nhãn AI. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 31 khung hình: crossfade 19, cut 12, đúng storyboard (timeline transition_in). Khung chuyển cảnh mờ dần sạch trong contact.png; các cut nối trong cùng cảnh (đồi chiều S01-01→S01-03, vũ trụ S02-01→S02-03 và S02-04→S02-05, mặt cắt S03-01→S03-03 và S04-01→S04-03, hoàng hôn S05-01→S05-02, trời đêm S06-01→S06-02) giữ nguyên nền và đối tượng chung, chỉ thêm lớp; không giật, không khung kẹt hai cảnh. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026, 'chỉ hỏi tôi 2 lúc') và sẽ xem bản cuối. Người duyệt chấm bằng cách đối chiếu khung mốc với giọng thật (timeline + phụ đề ngắt theo lặng thật): đồng hồ 4,50 s trong 'Mặt Trời bạn thấy lúc này là Mặt Trời của tám phút trước'; Khỉ ngạc nhiên 8,23 s trước 'hàng chục nghìn năm'; chuỗi sáng 14,10 s đúng 'Ánh sáng đi…'; quỹ đạo 26,67 s trong 'Trái Đất cũng vẫn quay quanh'; sóng lan 30,57 s đúng 'lực hút'; '170.000 năm' 56,13 s đúng lúc 'Đi lòng vòng'; hạt ma 67,37 s trước 'hạt ma'; hai cột và nhãn 87,4–88,5 s, Khỉ thích lắm 89,20 s trong 'y như một trăm nghìn năm trước'; vòng Mặt Trời thật 95,93 s trước 'thật ra nó đã lặn'; bình luận 112,70 s và Khỉ vui 113,20 s quanh 'Bình luận cho Khỉ biết nhé'. Không cue nào muộn hơn lời > 0,5 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: dấu tiếng Việt đủ ('chưa từng thấy', 'hơi ấm: hàng chục nghìn năm', 'vẫn quay thêm 8 phút', 'lực hút: tốc độ ánh sáng', 'chưa tới 1 mm đã va', 'cũ hơn cả chữ viết', 'hạt ma: neutrino', 'sâu dưới lòng núi, Ý', 'không khí bẻ cong, nâng hình lên', 'đừng nhìn thẳng Mặt Trời'…), ký hiệu '÷', '=', '+', '/' và dấu chấm phân cách nghìn hiển thị đúng font; không ô vuông thiếu chữ; console không lỗi (errors rỗng). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên ở S01-03 (hơi ấm hàng chục nghìn năm), thích lắm ở S04-07 (lõi vẫn sáng như 100.000 năm trước), vui ở S06-02 (mời bình luận); ảnh bìa không tính. Màn kết có logo Khỉ Khám Phá. PNG giữ tỉ lệ, không phóng quá cỡ (≤ 281/512 px, logo 540/1024 px). Khỉ ở góc phải dưới, không che bạn nhỏ, hai cột hay bong bóng, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907 và trắng trên tấm nền xanh đậm). |
