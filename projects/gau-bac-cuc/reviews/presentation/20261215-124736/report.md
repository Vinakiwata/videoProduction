# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** gau-bac-cuc
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-15T12:47:36+07:00 · **Chốt:** 2026-12-15T12:47:37+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:228c1f695dc5` |
| `00_brief/brief.yaml` | `5e5bd07c007aaca7` |
| `05_timeline/timeline.yaml` | `de7a0b805ae88260` |
| `02_design/storyboard.yaml` | `b215bf1801cb9f38` |
| `06_animation/assets.yaml` | `52d29d76a64c6ffc` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 16 khung hình, 1701 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 18 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 70 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 70 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 70 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 38 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc hai lượt, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: khớp storyboard ở 16 khung. Khung 0 (0,00 s) đủ: gấu to, sợi lông trong suốt, chữ móc, nhãn '#11'. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 16 khung: cắt cứng ở 2,0 s, 13,6 s, 32,2 s, 50,0 s (vào khoảng ngắt); crossfade ở các lần đổi ý còn lại; S04-02 lùi máy. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án sẽ xem bản cuối. Đối chiếu khung mốc với timeline + phụ đề: lời ngay khung 0; da đen 2,0 s; 'trắng tinh?' 4,0 s; gấu xanh 6,0 s; ống hút 9,9 s; 'Sai!' 13,6 s; đá bào 19,1 s; bọt 23,6 s; hắt tung 26,5 s; sợi lông 32,2 s; gấu trắng 37,3 s; tảo 40,9 s; chốt 46,9 s; khoảng ngắt 50,0–51,0 s giữ cảnh gấu không chữ; teaser 51,0 s; màn kết 53,6 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Be Vietnam Pro 700 và 800 nhúng base64 (OFL). Dấu tiếng Việt đủ ('lông không trắng!', 'hoá xanh lá!', 'Cảm ơn bạn đã xem!'). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): thắc mắc S01-03, ngạc nhiên S02-01, vui mừng S05-01. Màn kết có logo, không nhãn AI (quyết định chủ dự án). |
