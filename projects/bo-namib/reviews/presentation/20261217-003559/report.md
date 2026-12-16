# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** bo-namib
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-17T00:35:59+07:00 · **Chốt:** 2026-12-17T00:36:00+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:d2f65078bdfd` |
| `00_brief/brief.yaml` | `1196becc8bb6a47d` |
| `05_timeline/timeline.yaml` | `267e5cf339a8a48c` |
| `02_design/storyboard.yaml` | `7127f04c18727b97` |
| `06_animation/assets.yaml` | `cddc208325baf72e` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 23 khung hình, 2647 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 25 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 105 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 105 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 105 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 49 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu contact.png (81 khung mốc) với ảnh ghép storyboard: cảnh nằm lớp dưới, chữ trên tấm nền ở đầu khung, Khỉ góc dưới trái ở S01-03 và góc phải ở S05-02, S08-02, đúng vị trí. Xem contact_ui.png: chữ, Khỉ và nút đều nằm ngoài vùng giao diện che; chỉ râu bọ ở S01-01 lấn vào cột nút bên phải, là phần cảnh, không mất nghĩa. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Khung chuyển cảnh: crossfade hoà mượt, không chớp (ví dụ 9,43 s, 13,47 s, 19,00 s); zoom_through ở 39,57 s đi vào kính lúp; cut đúng chỗ khai. Không khung trống giữa cảnh. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Em đối chiếu khung với phụ đề theo giây: S04-02 kính lúp hiện ở 39,7 s, đúng lúc 'hạt sương li ti'; giọt lăn ở 42,6 s, đúng 'Giọt nặng rồi'; số 6.300 lít ở 73,1 s, đúng lời. Phần chấm bằng mắt và tai xin chủ dự án xem ở video cuối, như các tập trước. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Chữ dùng Be Vietnam Pro nhúng base64. Dấu chồng hiện đúng trong 'trồng cây chuối', 'nghiêng 23 độ', 'tập sau: bố mang bầu?', 'đã xem!'. Không ký tự rơi về font dự phòng. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ xuất hiện 3 lần (thắc mắc 7,7 s, ngạc nhiên 51,5 s, vui 75,7 s) và có logo ở cảnh kết; PNG giữ đúng tỉ lệ, không che bọ hay số liệu chính. |
