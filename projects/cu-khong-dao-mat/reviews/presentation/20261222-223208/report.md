# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** cu-khong-dao-mat
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-22T22:32:08+07:00 · **Chốt:** 2026-12-22T22:32:09+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:f08bd095dfbb` |
| `00_brief/brief.yaml` | `5953d01e6f551367` |
| `05_timeline/timeline.yaml` | `6a73cca3c2faa805` |
| `02_design/storyboard.yaml` | `ac1d90fe4dae6e06` |
| `06_animation/assets.yaml` | `70bbd726e0c56e1f` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 21 khung hình, 2183 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 22 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 65 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 65 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 65 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 32 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu check/contact.png với 02_design/frames: 21 khung đúng vị trí và lớp; cảnh phủ kín lớp dưới; ô X quang nhỏ, cung 270°, mũi tên gạch đặt đúng ô. contact_ui.png (giao diện nền tảng che nhiều nhất): chữ, nhãn loạt, Khỉ (góc dưới phải, riêng S03-03-b góc dưới trái) và nút THEO DÕI trong vùng an toàn. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Cắt gọn ở các mốc 2,93; 6,17; 9,90; 15,13; 18,60; 21,87; 26,57; 29,67; 33,53; 36,73; 40,43; 45,30; 49,63; 53,60; 57,83; 62,53; 66,13; 66,73; 69,73 s; S01-04-a sang -b crossfade (từ cổ người sang cổ cú, khung chuyển 12,10 s không trùng hình lạ). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Khung khớp lời theo phụ đề: hai ống mắt từ 0,00 s; mũi tên gạch 2,93 s đúng 'không đảo mắt'; cú quay mặt và cung 270° từ 6,17 s đúng 'quay cả cái đầu'; cổ người 9,90 s đúng 'rách mạch máu cổ'; cột cổ cú 12,0 s đúng 'xương cổ'; lưới 5% 15,13 s; ống mắt gom sáng 18,60 s; vồ mồi 21,87 s; 7 và 14 đốt 26,57 s; X quang 33,53 s đúng 'Năm 2013'; 4 mẹo 36,73 s; mẹo 1–4 đổi khung đúng 'Một:' 40,43 s, 'Hai:' 45,30 s, 'Ba:' 49,63 s, 'Bốn:' 53,60 s; cảnh báo 62,53 s; tập sau 66,73 s. 130 khung đầu và đoạn mẹo 1 (khung 1213–1360, sau khi tăng chuyển động động mạch) không đứng hình (freezedetect -60 dB). Chủ dự án xem bản có tiếng ở bản cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng (PRS-A03 đạt); dấu tiếng Việt đúng ở 'mắt hình ống?', 'không đảo mắt', 'nặng 5% cơ thể', 'Tập sau: khỉ đít đỏ'; ký tự ° và số trong vòng X quang hiển thị đúng. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc ở câu móc (0 s), ngạc nhiên khi '4 mẹo' (36,7 s), vui ở câu chốt (57,8 s), cộng logo màn kết; không che chữ hay vòng đánh số. |
