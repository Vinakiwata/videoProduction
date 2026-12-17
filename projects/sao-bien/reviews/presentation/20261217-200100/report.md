# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** sao-bien
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-17T20:01:00+07:00 · **Chốt:** 2026-12-17T20:01:01+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:9d4cec374450` |
| `00_brief/brief.yaml` | `889d1d968e77b4a8` |
| `05_timeline/timeline.yaml` | `a2c4d479048501ac` |
| `02_design/storyboard.yaml` | `96fa43eba49551d4` |
| `06_animation/assets.yaml` | `70d108c68aee45b6` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 20 khung hình, 2158 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 24 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 84 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 84 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 84 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 52 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu contact.png và contact_ui.png (81 khung mốc) với ảnh ghép storyboard: cảnh nằm lớp dưới, chữ trên tấm nền ở đầu khung, Khỉ ở góc dưới trái (S01-03, S05-01) và góc trên phải (S03-03), logo và nút ở cảnh kết; không chữ hay Khỉ nào rơi vào vùng giao diện tô mờ. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Chuyển cảnh: crossfade hoà mượt (6,97 s; 10,30 s; 26,90 s; 48,07 s), zoom_through vào chân ống ở 14,30 s và vào trong vỏ ở 31,00 s, cut giữa các khung cùng góc nhìn chếch S02-01→S02-03; không chớp hay khung trống ngoài khung ngắt chủ ý. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Đối chiếu khung với phụ đề theo giây: chân ống bám vỏ hiện 14,47 s, đúng 'Sao biển trèo lên con vẹm'; vạch sáng khe ở 24,60 s, đúng 'vỏ hé ra một khe nhỏ'; màng tràn qua khe ở 31,17 s, đúng 'lách qua khe hẹp'; mười vỏ rỗng ở 48,20 s. Chủ dự án xem bản có tiếng ở bản cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng base64; dấu chồng hiện đúng ở 'ăn bằng dạ dày lộn ra ngoài', 'cơ vẹm gồng không nghỉ', 'ếch đông cứng rồi sống lại?'; không ký tự rơi về font dự phòng. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ xuất hiện 3 lần (thắc mắc 8,5 s, ngạc nhiên 35,7 s, vui 54,5 s) và logo ở cảnh kết; PNG đúng tỉ lệ, không che sao biển hay chữ. |
