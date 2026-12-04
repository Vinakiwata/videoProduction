# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** diem-mu
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-03T08:04:49+07:00 · **Chốt:** 2026-12-03T08:04:51+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:68c5d48b5f33` |
| `00_brief/brief.yaml` | `3cc80b977295c98e` |
| `05_timeline/timeline.yaml` | `d13ca16e91ff8700` |
| `02_design/storyboard.yaml` | `5abd22c1ed9ebacb` |
| `06_animation/assets.yaml` | `3cd72035562a9604` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 26 khung hình, 3426 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 35 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 112 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 112 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 112 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 48 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (112 khung mốc chụp hai lượt xuôi rồi ngược, không lệch) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. S01: ảnh bìa đủ từ khung 0; phòng học + kính lúp soi mắt; khung cảnh 'nhưng bạn / chưa từng thấy'; mảng tối bị cọ tô. S02: mặt cắt mắt có chấm sáng chạy tới võng mạc; võng mạc phóng to + nhãn 'dây thần kinh'/'tế bào'; bó dây; vòng khoanh 'điểm mù: 1,5 mm'; máy ảnh. S03: trời đêm chín Mặt Trăng + Khỉ ngạc nhiên; hai mắt; tia phủ 'chỗ này mù, / mắt kia thấy'; '2. não tô vào'; đường thẳng. S04: tấm thử giữ nguyên dấu cộng và chấm suốt bốn khung, gợi ý điện thoại, chấm mờ đi, cọ nhỏ + Khỉ thích lắm. S05: phòng xưa, hai mẩu giấy (mẩu phải mờ đi), đại sảnh, bạch tuộc + thẻ so sánh. S06: khung tranh; bình luận + Khỉ vui; màn kết logo, nút, nhãn AI. Chữ hai dòng ngắt đúng chỗ cố định. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 26 khung hình: crossfade 17, cut 9, đúng storyboard. Khung chuyển cảnh mờ dần sạch trong contact.png; các cut nối trong cùng cảnh (khung cảnh S01-02→S01-03; bó dây S02-03→S02-04; hai mắt S03-02→S03-03; tấm thử S04-01→S04-02→S04-03→S04-04→S04-05; phòng xưa S05-01→S05-02) giữ nguyên nền và đối tượng chung, chỉ thêm hoặc bớt lớp; tấm thử không nhúc nhích qua các cut. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026) và sẽ xem bản cuối. Người duyệt đối chiếu khung mốc với giọng thật (timeline + phụ đề ngắt theo lặng thật): kính lúp 2,20 s trong 'một chỗ hoàn toàn không nhìn thấy'; cây cọ 9,63 s và mảng tối mờ 10,63 s ở 'giấu nó đi'; vòng khoanh 29,67 s trước 'không có một tế bào bắt sáng'; chín Mặt Trăng 40,27 s và Khỉ 40,97 s; tia phủ 48,70 s trước 'mắt kia vẫn thấy'; mảng tối mờ 54,43 s ở 'tô kín'; gợi ý điện thoại 62,67 s sau Nhắm mắt trái lại; khoảng lặng phép thử 69,1–72,1 s không có thay đổi gần chấm; chấm mờ 73,53 s trong 'chấm tròn bên phải biến mất'; mẩu giấy phải mờ 90,50 s ở 'một mẩu giấy biến mất'; thẻ bạch tuộc 97,33 s ở 'từ phía sau'; Khỉ vui 108,37 s ở 'Bình luận cho Khỉ'; nút THEO DÕI 111,10 s. Không cue nào muộn hơn lời > 0,5 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: dấu tiếng Việt đủ ('mỗi mắt có một chỗ mù', 'võng mạc: lớp bắt sáng', 'dây thần kinh nằm phía trước', '1 triệu sợi chui ra sau', 'che gần 9 Mặt Trăng', 'chỗ này mù, mắt kia thấy', 'nhắm mắt trái, nhìn dấu +', 'chấm tròn biến mất!', 'não tô bằng màu nền', 'trình diễn trước triều đình', 'bạch tuộc: không có điểm mù'), ký hiệu '+', ':', ',', '!', '?' hiển thị đúng font; không ô vuông; console rỗng. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S03-01 (gần chín Mặt Trăng), thích lắm S04-05 (não tô bằng màu nền), vui S06-02 (mời bình luận); ảnh bìa không tính. Màn kết có logo. PNG giữ tỉ lệ (≤ 281/512 px, logo 540/1024 px). Khỉ ở góc dưới phải, không che tấm thử, chín Mặt Trăng hay bong bóng, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907 và trắng trên tấm nền xanh đậm). |
