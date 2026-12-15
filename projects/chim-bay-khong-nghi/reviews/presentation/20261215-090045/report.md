# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** chim-bay-khong-nghi
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-15T09:00:45+07:00 · **Chốt:** 2026-12-15T09:00:46+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:258770b61203` |
| `00_brief/brief.yaml` | `22f8d576e98015fb` |
| `05_timeline/timeline.yaml` | `644f833d6c9b7e5f` |
| `02_design/storyboard.yaml` | `693f3030694461dd` |
| `06_animation/assets.yaml` | `8df3633bb6a9dac9` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 17 khung hình, 2213 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 19 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 75 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 75 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 75 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 50 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc hai lượt, 0 lỗi JS sau khi sửa rect âm chiều cao ở cảnh biển) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp, nền khớp storyboard ở 17 khung. Khung 0 (0,00 s) đủ: chim bay to, đường bay, chữ móc, nhãn loạt '#8'. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 17 khung: cắt cứng ở 3,5 s, 14,4 s, 39,8 s, 52,0 s; crossfade ở các lần đổi ý còn lại. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án sẽ xem bản cuối. Đối chiếu khung mốc với timeline + phụ đề: khung 0 có lời ngay; chim non cùng '5 tháng' 3,5 s; lịch + câu hỏi 5,8 s; biển 9,9 s; chân 14,4 s; ăn 20,8 s; ra đa 26,4 s; soi 32,3 s; mỡ 36,5 s; nội tạng 39,8 s; tim 45,3 s; bản đồ 48,8 s; cân 52,0 s; mọc lại 58,9 s; chốt 63,2 s; lạc đà 67,7 s; màn kết 70,6 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Be Vietnam Pro 700 và 800 nhúng base64 (OFL). Dấu tiếng Việt đủ ('13.560 km không đáp!', 'nội tạng tự teo lại', 'Cảm ơn bạn đã xem!'). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): thắc mắc S01-03, ngạc nhiên S03-03, vui mừng S05-02, không che chim. Màn kết có logo, không nhãn AI (quyết định chủ dự án). |
