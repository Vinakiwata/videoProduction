# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** gau-tui-van-tay
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-10T14:56:13+07:00 · **Chốt:** 2026-12-10T14:56:14+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:6c75979ff753` |
| `01_script/script.yaml` | `a0f4c914dfd73c96` |
| `00_brief/brief.yaml` | `ba9305f38fcf1081` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 29 đoạn kịch bản đều được phủ kín bởi 29 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 29 khung, 31 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 38 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 38 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 5 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 29 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 25 SVG thật + 4 PNG linh vật (/tmp/gt/c1–c3.png, comp.png) đủ 29 khung, mỗi khung một điểm nhìn chính: đầu ngón người và gấu túi (móc), màn hình hai vân, gấu túi trên cây, gấu túi mẹ con, bàn tay hai ngón cái, đệm đầu ngón phóng to, hai kiểu vân, câu hỏi 1, công viên Úc, kính điện tử, hai vân cạnh nhau, thẻ vân tay tinh tinh, kính lúp và cốc, gấu túi ngủ + dấu tích, chuột túi, cây tiến hoá, câu hỏi 2, hội tụ, hai bạn vẽ cùng tranh, tay nắm cành, chọn lá, đu xà, mặt cắt ma sát, ngón lướt vải, dấu hỏi, lời mời, ếch đóng băng, màn kết. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: gấu túi trên bạch đàn (SRC6); thú có túi, con trong túi (SRC5); hai ngón cái (SRC4, SRC6); vân là gờ song song (SRC2); vân móc/xoáy giống người, kính hiển vi điện tử (SRC1, SRC3); công viên ở Úc giữa thập niên 1990 (SRC1); 1975 tinh tinh (SRC1); chưa có vụ án (SRC3); chuột túi không vân, tách hơn 100 triệu năm, hội tụ, chọn lá, ma sát 2009, rung động (SRC1). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 5 SFX, mỗi cái gắn hành động: whoosh khung móc lúc lời vào; pop Khỉ ngạc nhiên S02-02; pop Khỉ thắc mắc S02-06 (câu hỏi móc 1); pop Khỉ vui S06-01; click nút THEO DÕI. Không quá 5 trong 10 giây, không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn, bóng nhẹ; gấu túi dùng chung koala()/koala_head()/fur() theo bản chủ dự án duyệt; vân tay mọi nơi dùng chung fprint() (vân móc, vân xoáy như vân người); bạn nhỏ stand_kid(), bàn tay hand() đã duyệt; sơ đồ ≤ 4 màu; không có 2 sơ đồ liền nhau (S02-05, S03-03, S03-08, S04-02, S05-02 xen cảnh). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá, khung 0 theo luật: 'vân tay như người!' 4 từ 80 px; các chữ khác ≤ 5 từ ở 72 px, nhãn 48 px; mọi chữ trên tấm nền xanh đậm, trong vùng an toàn (DSN-A05/A07/A08 đạt). Ký hiệu '=' đã bỏ, viết 'vân tay là đường gờ nhỏ'. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (20 cảnh _src/canh.py, 7 hình ve_hinh.py + 4 PNG) và ghép đúng ô; chuyển động: gấu túi đung đưa, bàn tay nhấp nhô, màn hình nhấp nháy, quả địa cầu xoay, ếch đông cứng nhấp nhô, ngón tay lướt, sơ đồ nảy/nhấp nháy; sơ đồ vào scale_in 0,3 s. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: gấu túi, chuột túi, tinh tinh, kính hiển vi, dấu vân, ếch gỗ đông cứng, nút THEO DÕI tự vẽ; linh vật của kênh; không người thật, không thương hiệu, không bản đồ thật (quả địa cầu cách điệu). |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 4,58 âm tiết/giây (tổng khoảng 97,5 s), 29 khung, đổi hình mỗi 1,8–5,7 s; khung dài nhất S05-02 (5,7 s, sơ đồ ma sát) có ngón nhấp nhô và điểm chạm nhấp nháy suốt khung; ba câu hỏi móc ở khoảng 20,6 s, 54,7 s, 72,8 s, mỗi câu trả lời trong vòng 3–10 giây. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một con gấu túi xuyên suốt (cây bạch đàn, mẹ con, ngủ, chọn lá, lời mời), một bạn nhỏ tóc búi, một nhà khoa học tóc bạc (công viên, phòng kính hiển vi); khung đầu ngón người–gấu túi lặp lại ở câu hỏi 2; thời gian một chiều 1975 → 1990s → 2009 → nay. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S02-02-a:ngac-nhien, S02-06-a:tham-hoi, S06-01-a:vui-mung) và có mặt ở cảnh kết S06-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
