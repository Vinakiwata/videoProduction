# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** mau-sac-bien-mat
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-03T15:38:22+07:00 · **Chốt:** 2026-12-03T15:38:23+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:eee709310e6a` |
| `00_brief/brief.yaml` | `f40e514f99ec6d8f` |
| `05_timeline/timeline.yaml` | `d2b3cfb479b810f3` |
| `02_design/storyboard.yaml` | `302bf0a5fe95dab9` |
| `06_animation/assets.yaml` | `bb5422203e008713` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 29 khung hình, 3164 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 23 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 123 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 123 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 123 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 26 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (123 khung mốc chụp hai lượt xuôi rồi ngược, không lệch, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. S01: ảnh bìa đủ từ khung 0; hình thử + bản xám phủ dần; mũi tên chỉ chấm. S02: hình thử đứng yên, kim đếm giây quanh chấm, chữ 20 / 15 / 10 / 5 giây; 'chớp mắt!'. S03: bản xám + 'có thể bạn đã thấy'; hình màu + nhãn 'hình không đổi 1 điểm ảnh' + Khỉ ngạc nhiên; bạn nhỏ cầm điện thoại gần mặt. S04: sách 1804; tế bào; mẩu giấy; tín hiệu lên não; mắt rung; cạnh sắc; sắc / mờ; tan vào nền; thấu kính. S05: bản xám → màu quay lại; bãi biển + Khỉ thích lắm; bình luận + Khỉ vui; màn kết. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 29 khung hình: crossfade 18, cut 11, đúng storyboard. Khung chuyển cảnh mờ dần sạch trong contact.png; các cut trong phép thử (S02-01 → S02-10) giữ nguyên hình thử cùng ô, chỉ đổi chữ đếm — xem các khung mốc đầu/giữa/cuối từng khung: hình thử không nhúc nhích, không chớp ở chỗ nối; chỉ kim đếm giây đổi góc. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026) và sẽ xem bản cuối. Người duyệt đối chiếu khung mốc với giọng thật (timeline + phụ đề): bản xám phủ dần từ 3,1 s trong 'sẽ nhạt dần rồi biến mất'; mũi tên 6,9 s ở 'thử ngay'; chữ '20 giây' cùng 'Bắt đầu' 13,03 s, '15 giây' 18,0 s, '10 giây' 23,0 s, '5 giây' 28,0 s, 'chớp mắt!' 33,0 s — đúng lời đếm và đồng hồ; Khỉ ngạc nhiên 41,3 s ở 'Màu chỉ mất trong đầu bạn'; nhãn 'mờ, ở rìa' 75,7 s ở 'ở rìa tầm nhìn'; màu quay lại 92,3 s ở 'màu quay lại'; Khỉ thích lắm 96,1 s; Khỉ vui 99,4 s ở 'Bình luận cho Khỉ'. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: dấu tiếng Việt đủ ('nhìn 20 giây, màu biến mất', 'nhìn chấm đen', 'chớp mắt!', 'màu nhạt dần, còn màn xám', 'màu mất trong đầu bạn', 'hiệu ứng Troxler, 1804', 'thần kinh thích thay đổi', 'mẩu giấy: lát sau quên mất', 'xê dịch: đánh thức', 'não lấp bằng màu xung quanh', 'hình đứng yên trên mắt: biến mất'), ký hiệu ':', ',', '!', '?' hiển thị đúng font; không ô vuông; chữ hai dòng ngắt đúng storyboard; không chữ tràn tấm nền (vp.measure sạch). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S03-02 (hình không hề đổi), thích lắm S05-02 (mắt chuyển động mới thấy), vui S05-03 (mời bình luận); ảnh bìa không tính. Màn kết có logo. PNG giữ tỉ lệ (≤ 281/512 px, logo 540/1024 px). Khỉ ở góc dưới phải, không che chấm nhìn, bạn nhỏ hay bong bóng, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907 và trắng trên tấm nền xanh đậm). |
