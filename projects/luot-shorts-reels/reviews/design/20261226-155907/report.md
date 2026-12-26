# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** luot-shorts-reels
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-26T15:59:07+07:00 · **Chốt:** 2026-12-26T15:59:08+07:00

## Kết luận: ❌ KHÔNG ĐẠT — điểm chất lượng 96/100

21 mục: 20 đạt, 1 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## ❗ Phải sửa trước khi đi tiếp

### DSN-A11 · [Nghiêm trọng] Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện
- **Hiện trạng:** Linh vật chưa đúng luật:
- asset A-KHI-LOGO: biểu cảm 'logo-kkp' không có trong brand.mascot (['doc-sach', 'logo', 'ngac-nhien', 'ngau', 'tham-hoi', 'thich-lam', 'vui-mung', 'yeu-trai-dat'])
- **Cách sửa:** Xem hiện trạng, sửa sản phẩm rồi duyệt lại.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:4037edfd5395` |
| `01_script/script.yaml` | `6d9b377fbda6c02b` |
| `00_brief/brief.yaml` | `ee4fbe45f1d02691` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 16 đoạn kịch bản đều được phủ kín bởi 18 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 18 khung, 21 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 19 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 19 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 4 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 18 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Đã xem storyboard.png (18 khung): mỗi khung một focal là cảnh toàn khung; S01-01 (ảnh bìa) là bàn tay cầm điện thoại có ba ô quay như máy đánh bạc, nhãn 'máy đánh bạc?' và 'Đời thường kỳ lạ #4' hiện sẵn từ khung 0, Khỉ thắc mắc góc phải dưới vùng an toàn; màn kết logo ở focal e1 (bản Reels: logo Khỉ Khám Phá, biểu cảm logo-kkp). |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời: S01-02 ô quay ra video chán rồi cực hay đúng 'có thể chán, cũng có thể cực hay'; S01-03 hộp gỗ có chim nhìn ra đúng 'chiếc hộp nuôi chim bồ câu'; S02-01 chim mổ nút, máng rơi hạt; S02-02 bộ đếm 10 cố định, chim nghỉ; S02-03 bộ đếm nhảy số, chim mổ liên tục; S02-04 tách ở 'Máy đánh bạc' (span 0,64): máng trống chim vẫn mổ → máy đánh bạc chung; S03-01 bát cơm, vùng não tối; S03-02 hộp quà, vùng não loé sáng; S03-03 cột video trôi một cái lấp lánh; S04-01 tách ở 'làm vùng phần thưởng' (0,37): bảng tin chọn riêng → hai phim chụp não; S04-02 sách có trang cuối cạnh bảng tin không đáy; S05 về lại khung đầu; tập sau ô gợi ý chữ. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 4 SFX có lý do: whoosh nhẹ khung 0; click khi chim mổ nút (nhãn 'mổ nút, có hạt'); pop khi nhãn tập sau hiện; pop khi nút THEO DÕI hiện. Mật độ ≤ 2 mỗi 10 s. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Theo style kênh và luật kín khung: mọi khung là cảnh tràn bốn mép (phòng ngủ tối, phòng thí nghiệm cũ, góc phòng đèn màu, góc lớp học có bảng, phòng đọc phim, bàn học, góc học tập); không sơ đồ trên nền phẳng. Màu cảnh lọc chỉ còn màu trong scene_palette + palette (lint SẠCH). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là nhãn ngắn ≤ 5 từ: 'máy đánh bạc?', 'chán hay cực hay?', 'bí mật: chim bồ câu', 'mổ nút, có hạt', 'thưởng đều: có nghỉ', 'may rủi: mổ mãi', 'hết hạt vẫn mổ', 'máy đánh bạc', 'quen thuộc: im', 'bất ngờ: bùng lên', 'lần vuốt nào?', 'chọn riêng', 'chọn riêng: sáng hơn', 'không có trang cuối', 'bạn đang kéo cần', 'Tập sau: AI chỉ đoán'. Cỡ 64–80 px trên tấm nền; DSN-A07 đạt sau khi rút nhãn S04-01-a. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Asset vẽ được bằng SVG: phòng ngủ, bàn tay và điện thoại, ô quay với hình thu nhỏ, hộp gỗ mặt cắt với chim bồ câu phẳng, nút, máng hạt, bộ đếm số, máy đánh bạc chung, bảng xanh vẽ não, bát cơm, hộp quà, hộp đèn với phim não, sách mở, bàn phím có ô gợi ý. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Không logo nền tảng, không thương hiệu máy đánh bạc; người xem chỉ là bàn tay và dáng ôm gối không nhận dạng; Khỉ là linh vật kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Khung dài nhất S02-01, S02-03, S03-03 (4,4 s) sẽ có chuyển động riêng ở 06 (chim mổ, số nhảy, cột video trôi); không khung nào > 5 s; S02-04 và S04-01 (5,3 s) đã tách hai khung. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: A-PHONG-NGU ở móc và chốt (khép vòng); hộp chim dùng cùng mặt cắt qua S02-01 → S02-04-a, chỉ đổi bộ đếm và máng; A-NAO-IM → A-NAO-SANG cùng góc lớp; phòng ngủ tối giữ cho các khung điện thoại. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ❌ Trượt | Linh vật chưa đúng luật:<br>- asset A-KHI-LOGO: biểu cảm 'logo-kkp' không có trong brand.mascot (['doc-sach', 'logo', 'ngac-nhien', 'ngau', 'tham-hoi', 'thich-lam', 'vui-mung', 'yeu-trai-dat']) |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
