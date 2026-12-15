# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** buou-lac-da
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-15T11:33:42+07:00 · **Chốt:** 2026-12-15T11:33:43+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:36713c3f37c3` |
| `00_brief/brief.yaml` | `b0a26acdaef23710` |
| `05_timeline/timeline.yaml` | `3c9172896d1c9e1c` |
| `02_design/storyboard.yaml` | `709e4574544b7b78` |
| `06_animation/assets.yaml` | `c5c10f9ee86dc072` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 17 khung hình, 1632 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 21 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 75 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 75 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 75 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 45 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc hai lượt, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: khớp storyboard ở 17 khung. Khung 0 (0,00 s) đủ: lạc đà to, bướu soi rỗng, giọt nước gạch, chữ móc, nhãn loạt '#10'. Đã sửa: bản sao hồng cầu trôi lạc ra ngoài mạch máu (đổi 'rise' sang nhấp nhô ngang). |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 17 khung: cắt cứng ở 2,1 s, 6,1 s, 9,1 s, 24,6 s; crossfade ở các lần đổi ý còn lại; S03-03 đẩy máy vào giọt máu. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án sẽ xem bản cuối. Đối chiếu khung mốc với timeline + phụ đề: lời ngay khung 0; 'không uống' 2,1 s; 'ở đâu?' 4,0 s; dạ dày 6,1 s; mỡ 9,1 s; bướu xẹp 11,9 s; ốc đảo 14,3 s; giọt máu 19,1 s; hồng cầu 21,2 s; mạch 24,6 s; vỡ 29,1 s; phồng 34,2 s; kho mỡ 36,8 s; ít nước 40,4 s; chốt 45,0 s; gấu 48,7 s; màn kết 51,3 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Be Vietnam Pro 700 và 800 nhúng base64 (OFL). Dấu tiếng Việt đủ ('không một giọt nước!', 'hồng cầu tròn: vỡ!', 'Cảm ơn bạn đã xem!'). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): thắc mắc S01-02-b, ngạc nhiên S03-03, vui mừng S05-01. Màn kết có logo, không nhãn AI (quyết định chủ dự án). |
