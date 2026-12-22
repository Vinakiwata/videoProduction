# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-22T15:56:44+07:00 · **Chốt:** 2026-12-22T15:56:45+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:19f54c3197f2` |
| `01_script/script.yaml` | `306e8bf0eac05f48` |
| `00_brief/brief.yaml` | `74aebe8c559abd91` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 15 đoạn kịch bản đều được phủ kín bởi 17 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 17 khung, 18 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 17 phần tử chữ, tương phản thấp nhất 5.41:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 17 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 4 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 17 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Đã xem ảnh storyboard.png: mỗi khung có một focal rõ. S01-01 cây thông lớn ở giữa; S04-01 nền nhà thờ với chữ lớn ở trên; S07-03 logo Khỉ là focal (chiếm khoảng một nửa chiều rộng), chữ Cảm ơn và nút THEO DÕI nhỏ hơn và nằm dưới, nên chỉ có một thứ chiếm sự chú ý chính. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đối chiếu với lời: S02-02 ba nền văn hoá trên nhãn đúng lúc lời nêu Ai Cập, Trung Quốc, Do Thái (enter.at 0,2); S03-02 hội nghề ở quảng trường khớp 'các hội nghề'; S04-01 Strasbourg 1539 đúng; S06-01-b bản đồ Anh, Mỹ, Canada đúng lời 'lan khắp nước Anh, Mỹ và Canada'; S05-01 không vẽ người, khớp truyền thuyết. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | SFX có lý do: whoosh nhẹ lúc cây thông xuất hiện ở S01-01 (câu hỏi mở đầu); click khi nhãn Strasbourg, 1539 hiện ở S04-01; pop khi báo London Illustrated News hiện ở S06-02 đúng lúc lời nói tới báo; pop khi nút THEO DÕI hiện ở S07-03. Không SFX đè lên từ khoá đang nói. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Phong cách flat: mỗi minh hoạ dùng 4 màu hoặc ít hơn trong palette (A-CAY-DEN, A-KICH-SAN, A-SU-SACH, A-BAO, A-BIEN-CAM); cảnh (scene) dùng scene_palette; chữ nằm trên tấm nền #0B3D91 theo text_plate; màu nhấn vàng và trắng đúng bộ nhận diện. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là từ khoá hoặc nhãn: 'vì sao cây thông?', 'xanh quanh năm', 'biểu tượng sự sống', 'Strasbourg, 1539', 'Freiburg, 1554', 'truyền thuyết', 'Windsor, 1848'. Không chép cả câu lời đọc. Nhãn dài nhất 'Ai Cập, Trung Quốc, Do Thái' 6 từ. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset là hình học phẳng: cây thông, sân khấu, sách, báo, bản đồ, biển cấm đều dựng bằng hình cơ bản và đường cong; cảnh nhà thờ Strasbourg và lâu đài Windsor vẽ ở mức đơn giản (tháp nhọn, tường, cờ), không cần quay hay ảnh thật. Asset khó nhất là A-DEM-TUYET (rừng đêm, nến); mô tả đã đủ để dựng. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Không có logo, nhân vật hay tác phẩm có bản quyền: Khỉ là linh vật của kênh; nút THEO DÕI tự thiết kế (A-NUT-THEO-DOI); nhà thờ Strasbourg và lâu đài Windsor vẽ như kiến trúc chung, không sao chép tranh nổi tiếng. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Kiểm thời gian từng khung: S01-01 (3,7 s) có mọi phần tử hiện sẵn từ khung 0 để làm ảnh bìa, lời câu hỏi chạy ngay; S03-01 có nhãn thứ hai lúc 0,45 khung; S02-02 nhãn thứ hai lúc 0,2 khung; S04-01 và S07-01 có Khỉ bật lên lúc 0,2 khung; S05-02 và S06-01-a có chữ hiện đầu khung. Các khung dài hơn 3 s đều có thay đổi bên trong (chuyển động lặp của cảnh đã vẽ ở 06). Khoảng lặng S05-03 và S07-02 chỉ 0,8 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: A-SU-SACH dùng lại cho S05-02 và S05-03 (khoảng lặng giữ hình, có lý do); A-CAY-DEN dùng lại ở S01-01, S07-01, S07-02 cùng vị trí (x24 y30); A-KICH-NGHE và cảnh hội nghề dùng lại trong S03-02-a và b (cùng cảnh, khác nhãn); thời gian đi từ trái sang phải, trên xuống dưới; các cắt giữa các khung khác cảnh đều có lý do. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 2 lần (S04-01-a:ngac-nhien, S07-01-a:ngau) và có mặt ở cảnh kết S07-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
