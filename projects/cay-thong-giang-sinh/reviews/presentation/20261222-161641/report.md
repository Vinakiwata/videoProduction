# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-22T16:16:41+07:00 · **Chốt:** 2026-12-22T16:16:42+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:98cf26f94f48` |
| `00_brief/brief.yaml` | `74aebe8c559abd91` |
| `05_timeline/timeline.yaml` | `47ea88f1800ebfa4` |
| `02_design/storyboard.yaml` | `2d46c68aa4deb1b4` |
| `06_animation/assets.yaml` | `9afa1d9ffabaff1b` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 17 khung hình, 2060 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 18 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 51 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 51 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 51 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 39 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu check/contact.png (57 khung mốc) với 02_design/frames: 17 khung đúng vị trí và thứ tự lớp; cảnh phủ kín khung ở lớp dưới cùng (S02-01, S03-02-a/b, S04-01, S04-02, S05-01, S06-01-a); chữ trên tấm nền xanh đậm ở trên cùng. contact_ui.png (lớp phủ nền tảng che nhiều nhất): chữ, Khỉ (x 62–82%, y 62–74%) và nút THEO DÕI (y 64–72%) đều nằm trong vùng an toàn, không dưới cột nút bên phải hay chú thích dưới đáy. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Mọi khung khai transition_in cut; contact.png cho thấy đổi khung gọn ở các mốc 4,33 s, 7,93 s, 13,17 s, 18,70 s, 27,57 s, 32,53 s, 38,07 s, 42,80 s, 47,17 s, 51,10 s, 54,00 s, 59,03 s, 64,13 s; S03-02-a sang -b giữ cùng cảnh, chỉ đổi nhãn. Không có khung giữa chuyển cảnh bị trùng hình hay giật. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Đối chiếu khung với phụ đề theo giây: cây thông và câu hỏi hiện từ 0,00 s đúng lời mở; cây rụng lá cạnh thông 4,33 s đúng 'nhiều loài cây rụng hết lá'; nhãn ba nền văn hoá trong cue 'Từ Ai Cập, Trung Quốc'; sân khấu kịch 13,17 s đúng 'vở kịch Thiên Chúa giáo'; quảng trường 18,70 s đúng 'các hội nghề'; Strasbourg 27,57 s và nhãn 1539 trước lời 'năm 1539'; biển cấm Freiburg 32,53 s; rừng đêm 38,07 s đúng 'Martin Luther thắp nến'; Windsor 47,17 s đúng 'Năm 1848'; bản đồ 51,10 s đúng 'lan khắp nước Anh, Mỹ và Canada'; báo 54,00 s; màn kết 64,13 s. Chuyển động lặp mềm (bob, twinkle, fall); cây mở đầu đung đưa và đèn nhấp nháy lệch nhịp nên 4,3 s đầu không đứng hình (freezedetect -60 dB trên 140 khung đầu: không có đoạn ≥ 4 s). Chủ dự án xem bản có tiếng ở bản cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Xem các khung có chữ ở cỡ thật trong contact.png: Be Vietnam Pro ExtraBold nhúng base64 (PRS-A03 đạt); dấu chồng 'thuyết', 'nghề', 'sử', 'Mỹ', 'Cảm ơn bạn đã xem!' hiển thị đúng, không rơi về font dự phòng; nhãn dài nhất 'Livonia: nay là Estonia, Latvia' xuống hai dòng trong tấm nền. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần ở điểm nhấn: thắc mắc ở câu hỏi mở đầu (0 s), ngạc nhiên ở Strasbourg 1539 (28 s), tự tin ở câu chốt (59,0–64,1 s), và logo Khỉ ở màn kết. Khỉ đặt góc dưới phải, không che cây hay chữ; PNG gốc không méo (ANI-A07 đạt); nền xanh đậm và chữ vàng/trắng theo bộ nhận diện. |
