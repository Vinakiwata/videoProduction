# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** bach-tuoc-tim
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-17T10:42:15+07:00 · **Chốt:** 2026-12-17T10:42:16+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:f48ba8c84c8a` |
| `00_brief/brief.yaml` | `29d15d38ef240fd3` |
| `05_timeline/timeline.yaml` | `1b5555e4848fd52a` |
| `02_design/storyboard.yaml` | `8084e9afc2c71589` |
| `06_animation/assets.yaml` | `67955675d1d273ae` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 25 khung hình, 2535 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 26 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 111 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 111 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 111 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 53 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu contact.png và contact_ui.png (81 khung mốc) với ảnh ghép storyboard: cảnh nằm lớp dưới, chữ trên tấm nền ở đầu khung, Khỉ ở góc dưới trái (S01-03) và góc trên phải (S07-02, S08-02), logo và nút ở cảnh kết; chữ, Khỉ và nút đều nằm ngoài vùng giao diện của nền tảng che. Chỉ đầu bạch tuộc ở khung 0 lấn vào cột nút bên phải; đó là phần cảnh, không mất nghĩa. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Chuyển cảnh: crossfade hoà mượt (vd. 11,57 s; 26,47 s; 40,90 s), zoom_through đi vào kính lúp ở 15,27 s, 33,40 s, 50,27 s, không chớp hay khung trống; cut đúng chỗ khai báo. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Em đối chiếu khung với phụ đề theo giây: kính lúp 3 tim hiện ở 15,4 s, đúng lúc 'ba quả tim'; ống nước tưới cây ở 41,0 s, đúng câu ví dụ; 'không chết!' ở 48,3 s; máy đo nhấp nhô lại ở 50,4 s, đúng 'tim đập lại'. Phần chấm bằng mắt và tai xin chủ dự án xem ở video cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng base64; dấu chồng hiện đúng ở 'bơi là tim ngừng?', 'đầy máu mới bóp', 'xài ô xi dự trữ', 'bơi: ngừng / bò: khoẻ'. Dấu gạch '20–40' nằm trong font, không ký tự nào rơi về font dự phòng. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ xuất hiện 3 lần (thắc mắc 8,3 s, ngạc nhiên 64,2 s, vui 74,2 s) và logo ở cảnh kết; PNG đúng tỉ lệ, không che bạch tuộc hay số liệu. |
