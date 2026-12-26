# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** ai-doan-chu-reels
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-27T00:57:11+07:00 · **Chốt:** 2026-12-27T00:57:12+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:9cb09d444c19` |
| `00_brief/brief.yaml` | `e8dad6b87e39dad1` |
| `05_timeline/timeline.yaml` | `52b77a63f6736ab5` |
| `02_design/storyboard.yaml` | `9b8e80f627bc100a` |
| `06_animation/assets.yaml` | `c1a5738cc99f0b48` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 15 khung hình, 1854 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 19 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 45 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 45 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 45 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 32 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu check/contact.png với 02_design/frames và tờ ghép: 15 khung đúng vị trí và lớp; cảnh tràn kín lớp dưới; bốn thẻ chữ ở S02-01 nằm đúng đầu ba mũi tên; Khỉ thắc mắc góc phải dưới ở S01-01 chỉ chạm mép tay, Khỉ ngạc nhiên cạnh điện thoại ở S03-03, Khỉ vui trên vùng tường ở S04-02 không che kính lúp; chữ, nhãn loạt và nút THEO DÕI trong vùng an toàn; màn kết bản Reels có logo Khỉ Khám Phá. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Cắt gọn ở các mốc 3,13; 7,63; 12,73; 17,20; 22,23; 26,03; 30,63; 35,30; 40,43; 45,63; 50,83; 55,10; 55,70; 58,77 s. Khung đầu mỗi cảnh chưa hiện nhãn (fade vào), giữa và cuối khung có nhãn; S02-01 thẻ chữ bật lần lượt; đoàn tàu dài chạy ngang liên tục, toa không lộ qua đầu máy (đã cắt sau lần kiểm đầu). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Khung khớp lời theo phụ đề: gõ điện thoại 0 s 'Gõ chữ chúc mừng'; màn trò chuyện 3,13 s 'Vậy AI viết cả bài văn'; ba gợi ý 7,63 s 'Bàn phím đã học'; kho chữ 12,73 s 'Chatbot học từ'; đoàn tàu 17,20 s 'Nhưng nó không nghĩ sẵn cả câu'; mảnh chữ 22,23 s; tàu dài 26,03 s 'Một câu trả lời dài'; bảng điểm 30,63 s 'Mỗi lần đoán'; hai máy 35,30 s 'Có chút may rủi'; sai mà chắc 40,43 s 'Và vì chỉ đoán chữ'; bàn phím = AI 45,63 s 'Tóm lại'; kiểm lại 50,83 s; tập sau 55,70 s; kết 58,77 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng (PRS-A03 đạt); dấu tiếng Việt đúng ở 'chúc mừng… sinh nhật?', 'Đời thường kỳ lạ #5', 'AI cũng đang đoán?', 'chữ dễ xảy ra nhất', 'chúc mừng', 'sinh nhật', 'năm mới', 'bạn', 'kho chữ khổng lồ', 'đoán từng mảnh', 'mảnh chữ', 'hàng trăm lần đoán', 'chấm điểm, chọn 1', 'hỏi 2 lần, 2 câu khác', 'sai mà rất chắc chắn', 'giống bàn phím, to hơn', 'kiểm lại điều quan trọng', 'Tập sau: cà phê lừa não', 'Cảm ơn bạn đã xem!'. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc ở câu móc (0 s), ngạc nhiên ở 'viết ra điều sai mà giọng rất chắc chắn' (41,9 s), vui ở 'hãy kiểm lại' (52,9 s), cộng logo màn kết; không che chữ hay vật chính. |
