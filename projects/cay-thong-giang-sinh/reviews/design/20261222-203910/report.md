# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-22T20:39:10+07:00 · **Chốt:** 2026-12-22T20:39:11+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 99/100

21 mục: 20 đạt, 1 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## Nên cải thiện (không chặn cổng)

- **DSN-A10 Ảnh phác thảo khớp storyboard hiện tại:** Ảnh phác thảo đã cũ so với storyboard/kịch bản. Chạy lại: python -m vp design preview <dự án> → 

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:cb631bba32cc` |
| `01_script/script.yaml` | `c597754945d4855b` |
| `00_brief/brief.yaml` | `74aebe8c559abd91` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 16 đoạn kịch bản đều được phủ kín bởi 17 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 17 khung, 18 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 18 phần tử chữ, tương phản thấp nhất 5.41:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 18 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 4 tiếng động, dày nhất 1 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ❌ Trượt | Ảnh phác thảo đã cũ so với storyboard/kịch bản. Chạy lại: python -m vp design preview <dự án> |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Đã xem storyboard.png (17 khung): mỗi khung một focal. S01-01 con dấu CHUYỆN BỊA đóng chéo giữa cây nến; S01-02 biển cấm bật lên trên rừng; S04-03 con dấu đóng lên sách; S06-03 logo Khỉ lớn, chữ và nút nhỏ hơn bên dưới. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời: S01-01 'Luther phát minh… chỉ là truyền thuyết' có con dấu; S01-02 'cấm dân chặt thông' có biển cấm; S01-03 'trên một sân khấu kịch' có sân khấu; S02-01 nhãn 'thời trung đại' vào ở 0,4 khung khi lời nói tới; S03-02 Strasbourg 1539; S05-01-a trang báo đúng 'một tờ báo ở Luân Đôn', -b Windsor đúng 'lâu đài Windsor' cuối câu; S05-02 bản đồ đúng 'Anh, Mỹ và Canada'. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | SFX có lý do: whoosh khung 0 (mở đầu, không im lặng); click khi nhãn Strasbourg 1539 hiện; pop khi con dấu đóng lên sách (S04-03, khoảng lặng nên không đè lời); pop khi nút THEO DÕI hiện. 4 SFX trong 57 s. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Phẳng theo bộ nhận diện: con dấu mới A-DAU-BIA dùng 2 màu (cam, trắng); các hình khác dùng lại đã duyệt (≤ 4 màu icon, cảnh theo scene_palette); chữ trên tấm nền xanh đậm. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là nhãn ngắn: 'Luther phát minh?', 'cấm chặt thông!', 'trên sân khấu?', 'Strasbourg, 1539', 'báo Luân Đôn, 1848'; dài nhất 'nhiều thế kỷ phong tục' 5 từ; không chép câu lời. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Asset vẽ được: chỉ thêm con dấu chữ nhật nghiêng có chữ lớn; còn lại dùng lại 13 hình đã vẽ và đã duyệt ở 06. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Không logo hay nhân vật bản quyền; trang báo vẽ giản lược, không chép bản khắc 1848; Khỉ là linh vật kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Thời lượng khung: mở đầu đổi hình ở 0; 3,3; 6,8 s (mỗi 3,3–3,5 s); S02-01 4,9 s có nhãn thứ hai lúc 0,4 khung; S02-02, S03-01, S04-01 là cảnh có chuyển động lặp (tuyết, cờ, nến) 4,4–4,6 s; S05-01 chia hai khung 3,7 và 3,1 s; khoảng lặng S04-03 có con dấu bật lên. Không khung nào > 5 s tĩnh. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: sân khấu S01-03 → S02-01 giữ cùng vị trí (match cut); sách S04-02 → S04-03 cùng vị trí, con dấu xuất hiện lại như ở khung 0 để khép vòng câu móc; cây A-CAY-DEN S06-01 → S06-02 cùng vị trí; cảnh Freiburg dùng lại ở S01-02 và S03-03 (người xem nhận ra lời hứa đã được trả). |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 2 lần (S03-02-a:ngac-nhien, S06-01-a:ngau) và có mặt ở cảnh kết S06-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
