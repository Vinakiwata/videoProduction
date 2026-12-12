# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** ca-map-greenland
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-12T22:17:20+07:00 · **Chốt:** 2026-12-12T22:17:21+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:8798c62a78b0` |
| `00_brief/brief.yaml` | `15afec2988a83114` |
| `05_timeline/timeline.yaml` | `c11e059e1afa6452` |
| `02_design/storyboard.yaml` | `e7b5c0342753b979` |
| `06_animation/assets.yaml` | `bd1f498d2bb707c6` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 17 khung hình, 2374 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 19 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 79 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 79 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 79 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 40 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc hai lượt xuôi rồi ngược, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp, nền khớp storyboard ở 17 khung. Khung 0 (0,00 s) đã đủ: cá mập lớn dưới băng, chữ móc, nhãn loạt '#7'. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 17 khung theo storyboard: cắt cứng ở 3,2 s (đồng hồ cát) và 17,6 s (đốt sống trơn); crossfade ở các lần đổi ý (7,3 s, 12,7 s, 20,7 s, 26,4 s, 32,0 s, 35,5 s, 41,3 s, 44,7 s, 49,8 s, 55,7 s, 61,1 s, 66,2 s, 72,2 s, 76,0 s); S03-02 đẩy máy vào con mắt. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án sẽ xem bản cuối. Đối chiếu khung mốc với timeline + phụ đề: khung 0 có lời ngay; đồng hồ cát cùng '150 tuổi' 3,2 s; giấy khai sinh cùng câu hỏi 7,3 s; vòng gỗ 12,7 s; 'quá mềm' 17,6 s; thước 20,7 s; chấm sáng 26,4 s; con mắt 32,0 s; thuỷ tinh thể 35,5 s; hạt cacbon 41,3 s; thử bom 44,7 s; 3 con nhỏ 49,8 s; tính ngược 55,7 s; 272 năm 61,1 s; vẫn bơi 66,2 s; chim 72,2 s; màn kết 76,0 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: 'Be Vietnam Pro' 700 và 800 nhúng base64 (OFL). Dấu tiếng Việt đủ ở mọi chữ ('sinh trước vua Quang Trung?', 'thuỷ tinh thể', 'dấu của các vụ thử bom', 'Cảm ơn bạn đã xem!'). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): thắc mắc S02-01, ngạc nhiên S04-04 và S05-02, không che cá mập hay hàng cá. Màn kết có logo, không nhãn AI (quyết định chủ dự án). PNG giữ tỉ lệ. |
