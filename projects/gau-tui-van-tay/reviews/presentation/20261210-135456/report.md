# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** gau-tui-van-tay
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-10T13:54:56+07:00 · **Chốt:** 2026-12-10T13:54:57+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:6eebe8276f99` |
| `00_brief/brief.yaml` | `ba9305f38fcf1081` |
| `05_timeline/timeline.yaml` | `a0df463006c6ae75` |
| `02_design/storyboard.yaml` | `6fb58edba143decf` |
| `06_animation/assets.yaml` | `09316d688f418de8` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 29 khung hình, 3054 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 31 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 137 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 137 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 137 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 46 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc chụp hai lượt xuôi rồi ngược, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard ở cả 29 khung. Khung 0 (0,00 s) đã đủ: đầu ngón người và gấu túi cùng vân móc, chữ móc 'vân tay như người!' 80 px, nhãn loạt 'Động vật kỳ lạ #4'. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 29 khung hình theo storyboard: cắt cứng trong 8 giây đầu, crossfade ở các lần đổi ý (ví dụ 11,1 s sang bàn tay, 21,8 s câu hỏi 1, 25,0 s công viên, 31,8 s hai vân, 56,3 s câu hỏi 2, 74,9 s câu hỏi 3, 98,7 s màn kết): khung chuyển cảnh mờ dần đúng; khung đầu của sơ đồ trống trước lượt vào là được phép; không khung trống giữa chừng (PRS-A04). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm và sẽ xem bản cuối. Đối chiếu khung mốc với giọng thật (timeline + phụ đề): khung 0 có lời ngay; kính hiển vi 2,0 s; cây bạch đàn 4,9 s; thú có túi 7,9 s; hai ngón cái 11,1 s; đường gờ 15,0 s; hai kiểu vân 18,2 s; câu hỏi 1 ở 21,8 s; công viên 25,0 s; kính điện tử 29,8 s; hai vân 31,8 s; 1975 tinh tinh 35,6 s; thám tử 41,0 s; chưa có vụ nào 45,2 s; chuột túi 48,4 s; cây tiến hoá 51,9 s; câu hỏi 2 ở 56,3 s; hội tụ 59,0 s; hai bạn vẽ 61,4 s; nắm cành 65,4 s; chọn lá 68,1 s; câu hỏi 3 ở 74,9 s; ma sát 76,8 s; rung động 82,7 s; chưa có lời giải 87,1 s; lời mời 91,2 s; cá mập 95,5 s; màn kết 98,7 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro' 700 và 800, font nhúng base64 (OFL). Dấu tiếng Việt đủ ở mọi khung chữ ('vân tay như người!', 'khó phân biệt!', 'sống trên cây bạch đàn', 'vì sao lại giống?', 'giữa những năm 1990', 'thám tử nhầm được?', 'tiến hoá hội tụ', 'cùng bài toán, cùng lời giải', 'mở khoá điện thoại!', 'Cảm ơn bạn đã xem!'). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S02-02, thắc mắc S02-06, vui S06-01, ở cạnh phải trên thân cây, không che gấu túi hay bạn nhỏ. Màn kết có logo, không nhãn AI (quyết định chủ dự án). PNG giữ tỉ lệ. |
