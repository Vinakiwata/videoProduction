# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-08T21:39:14+07:00 · **Chốt:** 2026-12-08T21:39:15+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:7ee3dc22aaa4` |
| `00_brief/brief.yaml` | `da9425add207d555` |
| `05_timeline/timeline.yaml` | `02ad579e077f172f` |
| `02_design/storyboard.yaml` | `9a256f2f89886a85` |
| `06_animation/assets.yaml` | `abdfa40083068547` |
| `@platforms` | `dir:8d37ce9cb705` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 91 khung hình, 9155 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 30 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 289 khung mốc 1920×1080: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 289 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube (video ngang) (trên 54 · dưới 120 · trái 96 · phải 96 px) ở 289 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 59 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Xem check/contact.png (khung đầu/giữa/cuối mọi khung hình): cảnh luôn là lớp dưới phủ kín 1920×1080, nhãn 84 px trên tấm nền xanh đậm ở góc trên trái, Khỉ phản ứng góc dưới phải (vd. S01-04-c 27,0 s); màn kết S08-03-a nền #0078E0 có logo, 'Cảm ơn bạn đã xem!', câu hỏi bình luận, nút ĐĂNG KÝ, Khỉ vui mừng, nhãn AI ở đáy — khớp storyboard. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Khung transition giữa chương (vd. 944 S02-01-a, 8491 S08-01-a, 8879 S08-03-a) cho thấy crossfade hai cảnh chồng mờ đúng khai báo; trong cùng chương là cut gọn. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Mốc khung lấy từ timeline giọng thật; giữa start/mid/end mưa rơi, xe nhún, quạt quay, áo lắc, giọt nồm rơi khác vị trí; nhãn pop vào ở đầu đoạn có từ khoá (vd. 'nước chiếm chỗ túi khí' từ 92,5 s khi lời nói 'Nước chiếm chỗ của túi khí'). Camera zoom/pan chậm mỗi khung. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Chữ dùng Be Vietnam Pro nhúng base64; dấu đầy đủ: 'nước chiếm chỗ túi khí', 'giả thuyết hàng đầu', 'thử: găng ẩm trước quạt', 'áp cao Xi-bia', 'tập sau: nồm'; presentation lint SẠCH (không chữ tràn). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ PNG gốc xuất hiện 3 phản ứng (tham-hoi S01-04-c, ngac-nhien S02-08-b, ngau S07-03-c) + vui-mung ở màn kết cùng logo tròn; nhãn 'Giọng đọc tạo bằng AI' 30 px sát mép dưới suốt màn kết (296–305 s ≥ 2 s). |
