# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** sua-bat-tu
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-10T11:43:14+07:00 · **Chốt:** 2026-12-10T11:43:16+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:34a3098d659e` |
| `01_script/script.yaml` | `4616102df6533960` |
| `00_brief/brief.yaml` | `908028a49805a2ff` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 30 đoạn kịch bản đều được phủ kín bởi 30 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 30 khung, 29 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 31 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 31 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 5 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 30 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 23 SVG thật + 4 PNG linh vật (/tmp/sb/ghep.png) đủ 30 khung, mỗi khung một điểm nhìn chính: sứa lớn (móc), sơ đồ quay ngược, bể sứa, bàn tay và sứa tí hon, cận sứa, sứa ăn phù du, vòng đời, sứa mờ dần, sứa sáng giữa đàn, sứa chìm co tròn, polyp, polyp nảy sứa, vòng lặp, tế bào đổi nghề, phòng thí nghiệm, lọ đầy polyp, chuỗi gen, cột gấp đôi, nhà khoa học, cá và sứa, tàu hàng, đảo và sứa, lời mời, gấu túi, màn kết. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: kích thước so móng tay, dạ dày đỏ, xúc tu (SRC1, SRC2); ăn phù du (SRC7); vòng đời thường và chết sau khi đẻ (SRC3); co tròn → polyp → sứa mới, chuyển biệt hoá (SRC1); lặp lại về lý thuyết (SRC8); lọ đầy polyp (SRC3); gen 2022 gấp đôi (SRC4, SRC5); lão hoá (SRC6); cá ăn (SRC6); tàu hàng và sứa khắp nơi (SRC2). Không bản đồ. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 5 SFX, mỗi cái gắn hành động: whoosh khung móc lúc lời vào; pop Khỉ ngạc nhiên S02-01; pop Khỉ thắc mắc S02-07 (câu hỏi móc 1); pop Khỉ vui S06-01; click nút THEO DÕI. Không quá 5 trong 10 giây, không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn, bóng nhẹ; con sứa dùng chung một hàm jelly() theo hình chủ dự án đã cho làm; polyp(), blob(), jar() dùng chung; bạn nhỏ dùng stand_kid()/hand() đã duyệt; sơ đồ ≤ 4 màu; không quá 2 sơ đồ liền nhau (S02-05+S02-06, S03-04+S03-05, S04-04+S04-05 rồi cảnh). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá, khung 0 theo luật: 'không chết vì già!' 4 từ 80 px; các chữ khác ≤ 5 từ ở 72 px, nhãn loạt 48 px; khung sứa mờ dần (S02-06, 1,4 s) không đặt chữ vì quá ngắn; mọi chữ trên tấm nền xanh đậm, trong vùng an toàn (DSN-A05/A07/A08 đạt). |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (15 cảnh _src/canh.py, 10 hình ve_hinh.py + 4 PNG) và ghép đúng ô; chuyển động mềm: sứa trôi lững lờ, phù du nhấp nháy, polyp đung đưa, sứa con nảy lên, vòng lặp quay, tế bào nhấp nháy, cá lao tới, tàu nhấp nhô, lấp lánh; sơ đồ vào scale_in 0,3 s. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: sứa, polyp, lọ, kính hiển vi, tàu, cá, đảo, gấu túi, nút THEO DÕI tự vẽ; linh vật của kênh; không người thật, không thương hiệu, không bản đồ. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 4,58 âm tiết/giây (tổng khoảng 96 s), 30 khung, không khung nào quá 5 s (dài nhất 4,9 s), đổi hình mỗi 1,4–4,9 s; ba câu hỏi móc ở khoảng 22,7 s, 47 s, 71,7 s, mỗi câu trả lời trong vòng 10 giây. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một con sứa bất tử xuyên suốt (biển, đáy, lọ, khắp nơi), một bạn nhỏ tóc búi (bể sứa, bàn tay, phòng thí nghiệm, lời mời); vòng đời đi một chiều rồi quay ngược đúng thứ tự sứa → cục tròn → polyp → sứa; thời gian một chiều 1980s → 2022 → ngày nay. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S02-01-a:ngac-nhien, S02-07-a:tham-hoi, S06-01-a:vui-mung) và có mặt ở cảnh kết S06-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
