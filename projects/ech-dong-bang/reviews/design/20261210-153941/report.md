# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** ech-dong-bang
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-10T15:39:41+07:00 · **Chốt:** 2026-12-10T15:39:44+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:78250a4fdecb` |
| `01_script/script.yaml` | `0cc8cbca95656e8d` |
| `00_brief/brief.yaml` | `2ab87cda860e27e1` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 31 đoạn kịch bản đều được phủ kín bởi 31 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 31 khung, 30 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 33 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 33 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 5 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 31 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 24 SVG thật + 4 PNG linh vật (/tmp/cm/c1–c3.png, comp.png) đủ 31 khung, mỗi khung một điểm nhìn chính: ếch đông cứng (móc), ếch tan băng nhảy đi, rừng tuyết, nhiệt kế, mặt cắt hồ, mặt cắt nền rừng, câu hỏi 1, mặt cắt cơ thể ba giai đoạn, mắt trắng đục, nhịp tim chậm, tim ngừng, câu hỏi 2, tế bào và băng, núi đường, lịch, nhiệt kế, ngày–đêm, tim não im lặng, 60% băng, mùa xuân, ba bước tan, tim với dấu hỏi, vũng trứng, lời mời, hà mã, màn kết. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: rừng lạnh Alaska, −45 °C, ếch thường dưới đáy hồ, ếch gỗ dưới lá (SRC1, SRC4); băng từ da theo mạch (SRC4); băng quanh cơ quan, mắt trắng (SRC1); tim chậm rồi ngừng (SRC5, SRC1); gan tiết đường, băng chỉ ngoài tế bào, 100 lần (SRC1); 7 tháng, −34 °C, tan–đông tích đường, tim não im lặng (SRC2, SRC3); 60% (SRC3); tan từ trong ra, chưa biết vì sao, đẻ trứng sớm (SRC1). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 5 SFX, mỗi cái gắn hành động: whoosh khung móc lúc lời vào; pop Khỉ thắc mắc S02-05 (câu hỏi 1); pop Khỉ ngạc nhiên S03-06 (câu hỏi 2); pop Khỉ vui S06-01; click nút THEO DÕI. Không quá 5 trong 10 giây, không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn, bóng nhẹ; ếch gỗ mọi khung dùng chung hàm frog() theo bản chủ dự án duyệt (ech_go_hinh_duyet_3), bản đông cứng cùng hàm; rừng thông pine(), tuyết snow_ground(); bạn nhỏ stand_kid(); sơ đồ ≤ 4 màu; không quá 2 sơ đồ liền nhau (S03-08+S03-09, S04-05+S04-06, S05-02+S05-03 rồi cảnh). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá, khung 0 theo luật: 'đóng băng rồi sống lại!' 4 từ 80 px; các chữ khác ≤ 5 từ ở 72 px, nhãn loạt 48 px; '%' và '°C' đi kèm lời đọc 'phần trăm', 'độ C'; mọi chữ trên tấm nền xanh đậm, trong vùng an toàn (DSN-A05/A07/A08 đạt). |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (18 cảnh _src/canh.py, 8 hình ve_hinh.py + 4 PNG) và ghép đúng ô; chuyển động: ếch nhảy vồng (bob 60/40) ở khung 2 và lời mời, ếch đông cứng rung nhẹ, băng và đường nhấp nháy, chấm chạy dọc nhịp tim, lịch nhấp nhô, hà mã nổi lặn; sơ đồ vào scale_in 0,3 s. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: ếch gỗ, rừng tuyết, mặt cắt cơ thể, tế bào, nhiệt kế, lịch, hà mã, nút THEO DÕI tự vẽ; linh vật của kênh; không người thật, không thương hiệu. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 4,58 âm tiết/giây (tổng khoảng 98,9 s), 31 khung, đổi hình mỗi 1,6–5,1 s; bằng chứng hình ngay giây 2,5 (ếch tan băng nhảy đi — bài học đường cong giữ chân video mây); bốn câu hỏi móc ở khoảng 18,9 s, 37,6 s, 55,8 s, 75,3 s, mỗi câu trả lời trong 2 giây. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một con ếch gỗ xuyên suốt (đông cứng → mặt cắt → tan → mùa xuân), một bạn nhỏ tóc búi (rừng tuyết, bàn đường, lời mời); mặt cắt cơ thể đi đúng thứ tự băng vào da → quanh cơ quan → đường toả ra; thời gian một chiều mùa thu → đông → xuân. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S02-05-a:tham-hoi, S03-06-a:ngac-nhien, S06-01-a:vui-mung) và có mặt ở cảnh kết S06-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
