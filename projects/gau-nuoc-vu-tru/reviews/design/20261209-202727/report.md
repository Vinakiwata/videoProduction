# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** gau-nuoc-vu-tru
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-09T20:27:27+07:00 · **Chốt:** 2026-12-09T20:27:30+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:a779263bdbb7` |
| `01_script/script.yaml` | `2e1f17ebec6adda4` |
| `00_brief/brief.yaml` | `e9bc4e5a9195300f` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 13 đoạn kịch bản đều được phủ kín bởi 13 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 13 khung, 17 asset, mọi tham chiếu hợp lệ. Asset chưa dùng: A-BINH-LUAN. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 14 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 14 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 5 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 13 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 11 SVG thật + 4 PNG linh vật (/tmp/gn/ghep.png) đủ 13 khung, mỗi khung một điểm nhìn chính: gấu nước hoạt hình lớn giữa vũ trụ (móc), hạt cát so với gấu nước, kính lúp soi rêu, sân có tường rêu, câu hỏi giữa vũ trụ, tàu vũ trụ mang hộp mẫu, khay viên khô dưới tia vũ trụ, nhỏ nước tỉnh lại, co thành viên, khối băng tan, lời mời, tôm tít, màn kết. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: sống sót ngoài vũ trụ (SRC1, SRC2); bé hơn hạt cát, sống trong rêu (SRC4); tàu vũ trụ 2007 (SRC2); 10 ngày chân không, tia vũ trụ (SRC3, SRC1); nhỏ nước tỉnh lại, có trứng (SRC1, SRC4); co thành viên (SRC5); đông đá 30 năm (SRC5). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 5 SFX, mỗi cái gắn hành động: whoosh khung móc lúc lời vào; pop Khỉ ngạc nhiên S02-02; pop Khỉ thắc mắc S02-03 (móc giữa bài); pop Khỉ vui S04-01; click nút THEO DÕI. Không quá 5 trong 10 giây, không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn, bóng nhẹ; gấu nước dùng chung một hàm (tardi() cho cảnh, bear() 4 màu cho sơ đồ), vẽ dễ thương, không chi tiết kính hiển vi ghê; bạn nhỏ dùng stand_kid() đã duyệt (cảnh nhỏ nước chỉ giữ một tay buông, tay kia cầm ống nhỏ giọt); sơ đồ ≤ 4 màu; không quá 2 sơ đồ liền nhau (mọi sơ đồ đứng giữa hai cảnh). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá, khung 0 theo luật mới: 'sống sót ngoài vũ trụ!' 4 từ 80 px; các chữ khác ≤ 5 từ ở 72 px, nhãn loạt 'Động vật kỳ lạ #1' 48 px; mọi chữ trên tấm nền xanh đậm, trong vùng an toàn (DSN-A05/A07/A08 đạt). |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (7 cảnh _src/canh.py, 6 hình ve_hinh.py + 4 PNG) và ghép đúng ô; chuyển động mềm: gấu nước trôi lững lờ, sao nhấp nháy, kính lúp đung đưa, tàu trôi, tia vũ trụ nhấp nháy, giọt nước rơi, băng nhỏ giọt, tôm tít đấm; vào bằng scale_in/pop/fade có ease. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: gấu nước, tàu vũ trụ, Trái Đất (không đường biên quốc gia), rêu, kính lúp, khối băng, tôm tít, nút THEO DÕI tự vẽ; linh vật của kênh; không người thật, không thương hiệu. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 4,58 âm tiết/giây (tổng khoảng 35,7 s), 13 khung, không khung nào quá 5 s; 10 giây đầu đổi hình ở 1,8 / 4,3 / 7,4 s, có nhân vật ở mọi khung (gấu nước, bạn nhỏ); móc giữa bài 'sống sao được?' ở khoảng 10,1 s (sau nhịp thở khoảng 11,5 s), trả lời ở S03 (khoảng 12–30 s). |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một gấu nước hoạt hình xuyên suốt (vũ trụ, kính lúp, đĩa nước, khối băng), một bạn nhỏ tóc búi (kính lúp, sân, thí nghiệm, lời mời); khung vũ trụ mở và lặp ở móc giữa bài; thời gian một chiều: 2007 bay lên → 10 ngày → về Trái Đất tỉnh lại. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S02-02-a:ngac-nhien, S02-03-a:tham-hoi, S04-01-a:vui-mung) và có mặt ở cảnh kết S04-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
