# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** gau-tui-van-tay
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-10T15:05:56+07:00 · **Chốt:** 2026-12-10T15:05:57+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:d4a8896803e8` |
| `00_brief/brief.yaml` | `ba9305f38fcf1081` |
| `05_timeline/timeline.yaml` | `dad46faa295de591` |
| `02_design/storyboard.yaml` | `e27b7937ffd829cd` |
| `06_animation/assets.yaml` | `9487d7e126396e05` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 29 khung hình, 3017 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 31 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 137 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 137 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 137 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 45 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc chụp hai lượt xuôi rồi ngược, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard ở cả 29 khung. Khung 0 (0,00 s) đã đủ: đầu ngón người và gấu túi cùng vân móc, chữ móc 'vân tay như người!' 80 px, nhãn loạt 'Động vật kỳ lạ #4'. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 29 khung hình theo storyboard: cắt cứng trong 8 giây đầu, crossfade ở các lần đổi ý (11,2 s sang bàn tay, 21,6 s câu hỏi 1, 24,8 s công viên, 31,5 s hai vân, 55,4 s câu hỏi 2, 73,4 s câu hỏi 3, 94,3 s teaser ếch, 97,3 s màn kết): khung chuyển cảnh mờ dần đúng; khung đầu của sơ đồ trống trước lượt vào là được phép; không khung trống giữa chừng (PRS-A04). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm và sẽ xem bản cuối. Đối chiếu khung mốc với giọng thật (timeline + phụ đề, bộ giọng 10/12 15:02): khung 0 có lời ngay; kính hiển vi 2,0 s; cây bạch đàn 4,9 s; thú có túi 8,0 s; hai ngón cái 11,2 s; đường gờ 15,1 s; hai kiểu vân 18,1 s; câu hỏi 1 ở 21,6 s; công viên 24,8 s; kính điện tử 29,5 s; hai vân 31,5 s; 1975 tinh tinh 34,8 s; thám tử 39,8 s; chưa có vụ nào 44,1 s; chuột túi 47,4 s; cây tiến hoá 51,2 s; câu hỏi 2 ở 55,4 s; hội tụ 58,1 s; hai bạn vẽ 60,4 s; nắm cành 64,4 s; chọn lá 66,9 s; câu hỏi 3 ở 73,4 s; ma sát 75,3 s; rung động 81,3 s; chưa có lời giải 85,6 s; lời mời 89,8 s; ếch đông cứng cùng 'Tập sau: có loài ếch đóng băng…' 94,3 s; màn kết 97,3 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro' 700 và 800, font nhúng base64 (OFL). Dấu tiếng Việt đủ ở mọi khung chữ ('vân tay như người!', 'khó phân biệt!', 'sống trên cây bạch đàn', 'vì sao lại giống?', 'giữa những năm 1990', 'thám tử nhầm được?', 'tiến hoá hội tụ', 'cùng bài toán, cùng lời giải', 'mở khoá điện thoại!', 'Cảm ơn bạn đã xem!'). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S02-02, thắc mắc S02-06, vui S06-01, ở cạnh phải trên thân cây, không che gấu túi hay bạn nhỏ. Màn kết có logo, không nhãn AI (quyết định chủ dự án). PNG giữ tỉ lệ. |
