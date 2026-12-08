# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** giong-ghi-am
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-02T13:32:35+07:00 · **Chốt:** 2026-12-02T13:32:36+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:f3b74c461cd4` |
| `00_brief/brief.yaml` | `b78fd9fb905ac059` |
| `05_timeline/timeline.yaml` | `1c3fa7920668f020` |
| `02_design/storyboard.yaml` | `693a1f5884c209d2` |
| `06_animation/assets.yaml` | `383ef838f15faf43` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 27 khung hình, 3377 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 31 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 121 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 121 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 121 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 56 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (121 khung mốc chụp hai lượt xuôi rồi ngược, không lệch) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. S01: ảnh bìa đủ từ khung 0; phòng ngủ 'đây là giọng mình sao?'; sóng mảnh 'cao hơn, mỏng hơn'; phòng thu ON AIR 'cả người dẫn / phát thanh cũng sốc'; điện thoại có dấu tích. S02: mặt cắt đầu 'hai con đường', '1. qua không khí', '2. qua xương sọ'; cột âm 'xương cộng thêm / âm trầm' + trầm/cao; micro mất phần trầm; núm BASS; công viên 'người khác nghe / như micro'. S03: bịt tai; thùng phuy 'ồm như trong / thùng phuy'; thanh dB tăng; tai giữa + Khỉ ngạc nhiên; thanh dB giảm 'giọng mình nhỏ đi / khoảng 20 dB'. S04: hai thẻ giọng 'vì bất ngờ'; phòng chấm '80 người chấm giọng', giọng cài lén tô cam 'có cả giọng của họ'; biểu đồ + Khỉ thích lắm; băng ghi âm 'từ năm 1966', kính lúp 'lộ cả sự hồi hộp'; 'chỉ chưa quen'. S05: nhóm bạn; bình luận + Khỉ vui; màn kết logo, nút, nhãn AI. Chữ hai dòng ngắt đúng chỗ cố định. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 27 khung hình: crossfade 20, cut 7, đúng storyboard. Khung chuyển cảnh mờ dần sạch trong contact.png; các cut nối trong cùng cảnh (phòng ngủ S01-01→S01-02, S03-01→S03-02; mặt cắt đầu S02-01→S02-02→S02-03; phòng chấm S04-02-a→b; băng ghi âm S04-04-a→b) giữ nguyên nền và đối tượng chung, chỉ thêm lớp; không giật. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026) và sẽ xem bản cuối. Người duyệt đối chiếu khung mốc với giọng thật (timeline + phụ đề ngắt theo lặng thật): đường không khí 24,83 s trong 'đi qua không khí'; đường xương 30,50 s trong 'đi ngay bên trong đầu'; thùng phuy 58,13 s trước 'trong thùng phuy'; Khỉ ngạc nhiên 67,10 s ở 'cơ nhỏ nhất cơ thể'; giọng cài lén 82,60 s trước 'có lén cài giọng'; Khỉ thích lắm 86,83 s ở 'hay hơn'; sóng rung 92,77 s trước 'để lộ cả'; bình luận 106,40 s và Khỉ vui 106,77 s quanh 'Bình luận cho Khỉ biết nhé'; nút THEO DÕI 109,60 s. Không cue nào muộn hơn lời > 0,5 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: dấu tiếng Việt đủ ('đây là giọng mình sao?', 'cao hơn, mỏng hơn', 'xương cộng thêm âm trầm', 'micro: mất phần trầm', 'ồm như trong thùng phuy', 'cơ nhỏ nhất cơ thể', 'giọng mình nhỏ đi khoảng 20 dB', 'vì bất ngờ', 'tự chấm hay hơn', 'lộ cả sự hồi hộp', 'giọng bạn bè vẫn nghe'), ký hiệu ':', ',', '?' hiển thị đúng font; không ô vuông; console rỗng. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S03-04 (cơ nhỏ nhất cơ thể nằm trong tai), thích lắm S04-03 (tự chấm giọng mình hay hơn), vui S05-02 (mời bình luận); ảnh bìa không tính. Màn kết có logo. PNG giữ tỉ lệ (≤ 281/512 px, logo 540/1024 px). Khỉ ở góc, không che tai giữa, cột tự chấm hay bong bóng, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907 và trắng trên tấm nền xanh đậm). |
