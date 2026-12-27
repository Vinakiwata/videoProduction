# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** huou-cao-co-7-dot-reels
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-27T22:22:17+07:00 · **Chốt:** 2026-12-27T22:22:18+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:daa34febbee8` |
| `00_brief/brief.yaml` | `fe80a9ae0eab5310` |
| `05_timeline/timeline.yaml` | `c2cf6ed214bf33e8` |
| `02_design/storyboard.yaml` | `421e3faecd324069` |
| `06_animation/assets.yaml` | `408a90624782cb4e` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 15 khung hình, 1810 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 19 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 45 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 45 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 45 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 30 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu check/contact.png và contact_ui.png với 02_design/frames và tờ ghép: 15 khung đúng vị trí và lớp; cảnh tràn kín lớp dưới; hươu cao cổ nằm trong vùng an toàn ở mọi cảnh (kể cả cảnh uống nước đã nâng lên); Khỉ thắc mắc cạnh chân hươu ở S01-01, Khỉ ngạc nhiên cạnh chân trước ở S04-01, Khỉ vui góc phải ở S05-01 không che người sờ gáy; chữ, nhãn loạt và nút THEO DÕI trong vùng an toàn, không vào vùng giao diện che; màn kết có logo Khỉ Khám Phá (bản Reels). |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Cắt gọn ở các mốc 4,37; 9,03; 11,97; 16,33; 19,60; 25,43; 29,37; 35,63; 39,57; 44,63; 49,83; 53,63; 54,23; 57,30 s. Khung đầu mỗi cảnh chưa hiện nhãn (fade vào), giữa và cuối khung có nhãn; S05-01 → S05-02 cùng cảnh, không giật. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Khung khớp lời theo phụ đề: hươu 7 đốt 0 s 'Cổ hươu cao cổ dài gần hai mét'; người cạnh hươu 4,37 s 'Vậy cổ dài nhờ đâu?'; cổ người 9,03 s 'Cổ bạn có bảy đốt'; thước kẻ 11,97 s 'Cổ hươu cũng bảy đốt'; hai hàng 16,33 s 'Không thêm đốt nào'; hàng thú 19,60 s 'Từ con chuột tới cá voi'; gen 25,43 s 'Vì những gen'; khoá 29,37 s 'Ở người'; T1 35,63 s 'Lạ hơn nữa'; tầm với 39,57 s 'Nhờ vậy'; uống nước 44,63 s 'Dù vậy'; sờ gáy 49,83 s 'Thử cúi đầu'; tập sau 54,23 s; kết 57,30 s, câu Theo dõi Khỉ Khám Phá. Chủ dự án xem lại ở bản cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng (PRS-A03 đạt); dấu tiếng Việt đúng ở '7 đốt, bằng cổ bạn?', 'Động vật kỳ lạ #23', 'cổ dài nhờ đâu?', 'cổ bạn: 7 đốt nhỏ', '1 đốt dài như thước kẻ', 'không thêm đốt', 'gần như đều 7', '1 gen, nhiều việc', 'số 7 bị khoá', 'đốt cổ thứ 8?', 'với xa thêm 50 phân', 'dạng chân uống nước', 'sờ đốt cổ thứ 7', 'Tập sau: mèo kêu meo', 'Cảm ơn bạn đã xem!'. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc ở câu móc (0 s), ngạc nhiên ở 'đốt lưng… như một đốt cổ thứ tám' (35,63 s), vui ở 'Thử cúi đầu rồi sờ gáy' (49,83 s), cộng logo màn kết; không che chữ hay vật chính. |
