# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** tom-tit-cu-dam
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-10T08:11:19+07:00 · **Chốt:** 2026-12-10T08:11:20+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:f8be0f7fc7bd` |
| `01_script/script.yaml` | `7cbd7c2ed97e15a6` |
| `00_brief/brief.yaml` | `fcafee274203d5dc` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 12 đoạn kịch bản đều được phủ kín bởi 12 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 12 khung, 17 asset, mọi tham chiếu hợp lệ. Asset chưa dùng: A-BINH-LUAN. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 13 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 13 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 5 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 12 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 11 SVG thật + 4 PNG linh vật (/tmp/tt/ghep.png) đủ 12 khung, mỗi khung một điểm nhìn chính: tôm tít lớn đấm nứt kính bể (móc), bàn tay cạnh tôm tít cùng cỡ, vòng cung tốc độ và đồng hồ, lò xo yên ngựa, câu hỏi trên rạn đá, bong bóng hơi, bong bóng vỡ loé sáng, vỏ ốc vỡ, bể nứt phụt nước 1998, lời mời, sứa, màn kết. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: vỡ kính bể (SRC3); cỡ bàn tay (SRC4); chưa tới 0,003 giây (SRC3); lò xo yên ngựa (SRC1); bong bóng hơi trước tay đấm và vỡ thành cú thứ hai, loé sáng (SRC1, SRC5, SRC3); vỡ vỏ ốc (SRC5, SRC2); 1998 thủng kính 6 li (SRC3). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 5 SFX, mỗi cái gắn hành động: whoosh khung móc lúc lời vào; pop Khỉ ngạc nhiên S01-02; pop Khỉ thắc mắc S02-03 (móc giữa bài); pop Khỉ vui S04-01; click nút THEO DÕI. Không quá 5 trong 10 giây, không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn, bóng nhẹ; tôm tít dùng chung một hàm mantis() ở mọi cảnh; bàn tay dùng hand() kiểu chủ dự án đã duyệt (ngón thon, có tay áo nối vào); cảnh dùng scene_colors (đã đổi màu nước, thân tôm, chân, san hô về bảng màu cảnh); sơ đồ ≤ 4 màu; không quá 2 sơ đồ liền nhau (S02-01+S02-02 rồi cảnh; S03-01+S03-02 rồi cảnh; S04-02 rồi màn kết). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá, khung 0 theo luật mới: 'đấm vỡ kính bể!' 4 từ 80 px; các chữ khác ≤ 5 từ ở 72 px, nhãn loạt 48 px; mọi chữ trên tấm nền xanh đậm, trong vùng an toàn (DSN-A05/A07/A08 đạt). |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (6 cảnh _src/canh.py, 7 hình ve_hinh.py + 4 PNG) và ghép đúng ô; chuyển động mềm: tôm tít nhún như đấm, vết nứt nhấp nháy, bọt nổi, tay đấm vung, lò xo sáng tối, bong bóng nhấp nháy, loé sáng, sứa trôi; sơ đồ vào scale_in 0,3 s để hiện gần như ngay khi cắt cứng. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: tôm tít, bể cá, bàn tay, ốc, lò xo, sứa, nút THEO DÕI tự vẽ; linh vật của kênh; không người thật, không thương hiệu. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 4,58 âm tiết/giây (tổng khoảng 35,4 s), 12 khung, không khung nào quá 5 s; 12 giây đầu đổi hình ở 2,0 / 5,1 / 8,6 s, có nhân vật ở khung móc (tôm tít) và khung 2 (bạn nhỏ); móc giữa bài 'trúng hai lần?' ở khoảng 12,4 s, trả lời ở S03-01/02 (khoảng 15–21 s). |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một con tôm tít xuyên suốt (bể, rạn đá, phòng), một bạn nhỏ tóc búi (bàn tay, bể nứt, lời mời); nhân quả một chiều: lò xo → tay đấm nhanh → bong bóng → cú thứ hai → vỡ vỏ → vỡ kính; khung móc và khung 1998 khép vòng lời hứa tiêu đề. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-02-a:ngac-nhien, S02-03-a:tham-hoi, S04-01-a:vui-mung) và có mặt ở cảnh kết S04-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
