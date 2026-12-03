# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** ban-trung-sao-hoa
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-01T15:12:10+07:00 · **Chốt:** 2026-12-01T15:12:11+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:d4e3e7e0c352` |
| `00_brief/brief.yaml` | `21a9c1bea669e9bb` |
| `05_timeline/timeline.yaml` | `dcc0a103bdd939e0` |
| `02_design/storyboard.yaml` | `ba2f0389008c653d` |
| `06_animation/assets.yaml` | `c7fe3c7f8e039828` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 26 khung hình, 3342 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 32 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 116 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 116 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 116 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 36 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (116 khung mốc chụp hai lượt xuôi rồi ngược, không lệch) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. S01: ảnh bìa đủ từ khung 0; hệ Mặt Trời quay '24 km mỗi giây'; Sao Hỏa lướt qua Trái Đất 'chưa đầy 9 phút'; bề mặt Sao Hỏa 'hố rộng 45 km' + Khỉ + 'làm sao bắn trúng?'. S02: huy hiệu 1 'cùng chạy'; 'Trái Đất: gần 30 km/giây'; bệ phóng; xe khách; nửa elip 'chỉ cần đẩy thêm'; thanh tốc độ 'chỉ thêm khoảng / 3 km/giây' (đặt xuống dòng cố định sau khi thấy số 3 rơi rời đơn vị) + 'Trái Đất: 30' / '+ 3'. S03: huy hiệu 2 + dấu X; chỗ hẹn + Sao Hỏa chạy tới; sân bóng; đường thẳng gạch + nửa elip; lực hút; '472 triệu km' / '203 ngày'; góc 45° / '26 tháng một lần'. S04: ăng ten + huy hiệu 3; tín hiệu; nắn đường; vùng hạ cánh + Khỉ thích lắm; 'Sao Hỏa đuổi kịp tàu!'. S05: ba thẻ; bình luận + Khỉ vui; màn kết logo, nút, nhãn AI. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 26 khung hình: crossfade 19, cut 7, đúng storyboard. Khung chuyển cảnh mờ dần sạch trong contact.png; các cut nối trong cùng cảnh (hệ Mặt Trời S02-01→S02-02, sơ đồ quỹ đạo S03-01→S03-02, S03-04→S03-05→S03-06, S04-03→S04-04, ăng ten S04-01→S04-02) giữ nguyên nền và đối tượng chung, chỉ thêm lớp; không giật. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026) và sẽ xem bản cuối. Người duyệt đối chiếu khung mốc với giọng thật (timeline + phụ đề ngắt theo lặng thật): Khỉ ngạc nhiên 10,17 s trong 'hố rộng bốn mươi lăm ki lô mét'; '+ 3' 35,43 s đúng 'chừng ba ki lô mét'; dấu X 40,60 s trong 'chỗ Sao Hỏa đang đứng'; chỗ hẹn 43,10 s trong 'ngắm vào chỗ Sao Hỏa sẽ tới'; nửa elip vẽ từ 51,53 s đúng 'Thật ra nó lượn nửa vòng elip'; Khỉ thích lắm 90,83 s trước 'tám ki lô mét'; Sao Hỏa đuổi kịp 94,97 s trước 'chính Sao Hỏa chạy nhanh hơn'; bình luận 103,87 s và Khỉ vui 104,73 s quanh 'Bình luận cho Khỉ biết nhé'. Không cue nào muộn hơn lời > 0,5 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: dấu tiếng Việt đủ ('chưa đầy 9 phút', 'hố rộng 45 km', 'làm sao bắn trúng?', 'Trái Đất: gần 30 km/giây', 'tên lửa đã chạy sẵn', 'như ném bóng trên xe', 'ngắm chỗ nó sẽ tới', 'không bay thẳng: lượn nửa elip', 'tắt máy, Mặt Trời uốn cong', 'đi trước 45°', 'ăng ten theo dõi', 'vùng hạ cánh: chừng 8 km', 'Sao Hỏa đuổi kịp tàu!'), ký hiệu '/', '°', '+', ':' hiển thị đúng font; không ô vuông; console không lỗi. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S01-03 (vẫn hạ cánh trúng hố 45 km), thích lắm S04-05 (vùng hạ cánh chừng 8 km), vui S05-02 (mời bình luận); ảnh bìa không tính. Màn kết có logo. PNG giữ tỉ lệ (≤ 281/512 px, logo 540/1024 px). Khỉ ở phải dưới, không che tàu tự hành, vùng hạ cánh hay bong bóng, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907 và trắng trên tấm nền xanh đậm). |
