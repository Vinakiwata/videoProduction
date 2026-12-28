# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** ca-phe-tinh-reels
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-28T23:29:11+07:00 · **Chốt:** 2026-12-28T23:29:11+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:34b5bd502755` |
| `00_brief/brief.yaml` | `9937c514168f8759` |
| `05_timeline/timeline.yaml` | `351525819817b949` |
| `02_design/storyboard.yaml` | `16153f847cd7851d` |
| `06_animation/assets.yaml` | `f468a04ef7c65d20` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 20 khung hình, 2189 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 23 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 72 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 72 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 72 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 42 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu check/contact.png và contact_ui.png với 02_design/frames và tờ ghép: 20 khung đúng vị trí và lớp; cảnh tràn kín lớp dưới; hàng ổ khoá, ly phin, người và giường đều trong vùng an toàn, không vào vùng giao diện che; Khỉ thắc mắc cạnh ly ở S01-04, Khỉ ngạc nhiên trên kệ trái ở S04-01, Khỉ vui trên bàn giữa ly và giường ở S05-02; chữ, nhãn loạt và nút THEO DÕI trong vùng an toàn; màn kết có logo Khỉ Khám Phá (bản Reels). |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Cắt gọn ở các mốc 3,3; 5,27; 9,07; 15,7; 19,17; 22,77; 29,97; 32,4; 40,5; 50,1; 60,37; 65,6; 66,2; 69,93 s; crossfade/zoom_through mượt ở 12,6; 15,7; 26,97; 36,1; 45,83; 56,3 s. Khung đầu chuyển cảnh chưa hiện nhãn (fade vào), giữa và cuối khung có nhãn; S03-02 → S03-03 cùng cảnh, camera lùi ra không giật. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Khung khớp lời theo phụ đề: ly phin 0 s 'Ly cà phê đen này'; cân 3,3 s 'Một quả chuối'; hai người 5,27 s 'Vậy mà uống cà phê xong'; dấu hỏi 9,07 s 'Không có năng lượng'; lời nhắn 12,6 s 'Buồn ngủ'; não 15,7 s 'Cả ngày bạn thức'; ổ khoá 19,17 s 'chiếc chìa khoá'; ổ sáng 22,77 s 'Chìa cắm càng nhiều'; hai chìa 26,97 s 'Caffeine'; chìa giả 29,97 s 'Nó chen vào'; bị chặn 32,4 s; tóm lại 36,1 s; ngủ 15 phút 40,5 s 'Lạ hơn nữa'; dọn chìa 45,83 s; hàng chờ 50,1 s; nửa ngày 56,3 s; lịch 60,37 s; tập sau 66,2 s; kết 69,93 s, câu Theo dõi Khỉ Khám Phá. Chủ dự án xem lại ở bản cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng (PRS-A03 đạt); dấu tiếng Việt đúng ở '2 calo', '105 calo', 'tỉnh hẳn?', 'lấy gì làm bạn tỉnh?', 'Đời thường kỳ lạ #6', 'một lời nhắn', 'chìa và ổ khoá', 'mệt rồi!', 'chìa giả', 'lời nhắn bị chặn', 'chặn lời nhắn mệt', 'cà phê + ngủ 15 phút', 'dọn bớt chìa cũ', 'chỉ bị hoãn', '5 tiếng còn một nửa', 'ly cuối trước 6 tiếng', 'Tập sau: trân châu từ củ gì?', 'Cảm ơn bạn đã xem!'. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc ở câu hỏi chốt (9,07 s), ngạc nhiên ở 'Lạ hơn nữa' (40,5 s), vui ở việc làm được (60,37 s), cộng logo màn kết; không che chữ hay vật chính. |
