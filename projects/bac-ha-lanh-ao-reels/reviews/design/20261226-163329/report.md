# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** bac-ha-lanh-ao-reels
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-26T16:33:29+07:00 · **Chốt:** 2026-12-26T16:33:30+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:5df0bce22e2a` |
| `01_script/script.yaml` | `d5dc04858000a174` |
| `00_brief/brief.yaml` | `a9a0f1658027823e` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 16 đoạn kịch bản đều được phủ kín bởi 20 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 20 khung, 23 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 21 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 21 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 4 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 20 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Đã xem storyboard.png (20 khung): mỗi khung một focal là cảnh toàn khung; S01-01 (ảnh bìa) là viên kẹo bạc hà với nhiệt kế chỉ ấm và hơi lạnh bay lên, nhãn 'không hề lạnh?' và 'Vị giác kỳ lạ #9' hiện sẵn từ khung 0, Khỉ thắc mắc góc phải dưới vùng an toàn; màn kết logo ở focal e1 (bản Reels: logo Khỉ Khám Phá, biểu cảm logo-kkp). |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời: S01-02 người ngậm kẹo, nhiệt kế đứng yên đúng 'thân nhiệt bạn không hề đổi'; S01-03 chuông trên đầu dây thần kinh cạnh huy chương; S02-01 cổng xanh mở khi gió lạnh; S02-02 phân tử menthol bám vào cổng; S02-03 tín hiệu lên não quàng khăn; S02-04 tách ở 'cả hai nằm trong' (0,46): hai cổng ớt/bạc hà → huy chương (gọi lại khung S01-03); S03-01 vườn bạc hà có sâu; S03-02 tách ở 'và tinh dầu' (0,44): túi dầu → sâu lùi, kiến bỏ đi; S03-03 thang mát/buốt; S04-01 cốc nước bùng bông tuyết; S04-02 tách ở 'nhưng thân nhiệt' (0,39); S05-01 tách ở 'Muốn hạ nhiệt thật' (0,52); tập sau quả hồng và chén trà. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 4 SFX có lý do: whoosh nhẹ khung 0; click khi menthol bám vào cổng (nhãn 'menthol mở cổng'); pop khi nhãn tập sau hiện; pop khi nút THEO DÕI hiện. Mật độ ≤ 2 mỗi 10 s. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Theo style loạt và luật kín khung: mọi khung là cảnh tràn bốn mép (bếp ban ngày, bề mặt lưỡi phóng to, nền ấm/lạnh chia đôi, vườn bạc hà, lá phóng to, công viên nắng, bàn trà); không sơ đồ trên nền phẳng. Màu cảnh lọc chỉ còn màu trong scene_palette + palette (lint SẠCH). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là nhãn ngắn ≤ 5 từ: 'không hề lạnh?', 'nhiệt độ không đổi', 'chuông báo lạnh', 'cổng báo lạnh', 'menthol mở cổng', 'não tin là lạnh', 'ớt nóng, bạc hà lạnh', 'giải Nô-ben', 'vì sao?', 'túi dầu trên lá', 'vũ khí chống sâu', 'chỉ đủ báo mát', 'nước buốt hơn', 'người thấy mát', 'thân nhiệt lại tăng', 'đừng tin cảm giác mát', 'nước và bóng râm', 'Tập sau: vị chát'. Cỡ 64–80 px trên tấm nền; DSN-A07 đạt; không dùng ký tự '…'. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Asset vẽ được bằng SVG: kẹo sọc, nhiệt kế, người phẳng nhìn nghiêng, bề mặt lưỡi với gai, dây thần kinh và cổng, phân tử menthol, não quàng khăn, quả ớt, lá bạc hà, huy chương chung, vườn, lá phóng to với túi dầu, sâu, kiến, cốc nước, bông tuyết, người chạy, nhiệt kế thân nhiệt, ghế đá, cây bóng mát, quả hồng, chén trà. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Không logo hay nhãn hiệu kẹo; huy chương vẽ chung không chép mẫu huy chương Nobel; người là hình phẳng không nhận dạng; Khỉ là linh vật kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Khung dài nhất S04-01 (4,6 s), S01-03 (4,4 s) và S05-03 (4,0 s) sẽ có chuyển động riêng ở 06 (bông tuyết bùng quanh cốc, chuông rung, hơi trà bay); không khung nào > 5 s sau khi tách S02-04, S03-02, S04-02, S05-01. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: bếp ban ngày cho các khung đồ thật (kẹo, thang, cốc); bề mặt lưỡi giữ qua S01-03 → S02-02; A-HUY-CHUONG dùng lại ở S02-04-b (gọi lại lời hứa giải Nô-ben); A-LA-DAU → A-SAU-CHAY cùng chiếc lá; công viên giữ qua S04-02 → S05-01. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 2 lần (S04-01-a:ngac-nhien, S05-01-b:vui-mung) và có mặt ở cảnh kết S05-04-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
