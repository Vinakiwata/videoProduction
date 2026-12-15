# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** toi-min-hai-ngan
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-15T22:41:53+07:00 · **Chốt:** 2026-12-15T22:41:55+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:fb409e41af72` |
| `01_script/script.yaml` | `8c3aa834954e10d6` |
| `00_brief/brief.yaml` | `fbcc98886eb393c3` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 16 đoạn kịch bản đều được phủ kín bởi 16 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 16 khung, 19 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 16 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 16 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 8 tiếng động, dày nhất 3 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 16 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng SVG thật + PNG linh vật (/tmp/toi/c1.png, c2.png) cả 16 khung, mỗi khung một điểm nhìn: khung 0 tép tỏi trắng to + sóng mùi trên nền xanh đêm, chữ 'tỏi nguyên không mùi!' 80 px, nhãn 'Vị giác kỳ lạ #2'; bệnh nhân ăn qua ống; củ tỏi dấu hỏi + Khỉ thắc mắc; mặt cắt mìn hai ngăn; vỡ vách bùng mùi; sâu bò tới tép tỏi trong đất; sâu bỏ chạy + Khỉ ngạc nhiên; cơ thể có mạch máu; phổi thở ra; bàn chải gạch chéo + đồng hồ + Khỉ vui; thớt tỏi đập + đồng hồ; táo; tép tỏi yên (2 khung, có khoảng ngắt); hành; màn kết. Không quá 2 sơ đồ liền nhau (S02-01/S02-02; S04-01/S04-02). |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng nguồn: hai ngăn chứa chất không mùi và enzyme, vỡ ngăn mới gặp nhau (SRC2, SRC3); allicin là chất tự vệ khi mô bị cắn phá (SRC1); ăn qua ống vẫn thở ra mùi tỏi, 24 giờ sau vẫn còn (SRC4); chất mùi vào máu, tới phổi (SRC7); đập trước khi nấu (SRC6); táo sống giảm mùi (SRC5). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 7 SFX gắn hành động: whoosh nhẹ khung 0; pop chữ ống thông; pop Khỉ thắc mắc; click vỡ vách; pop Khỉ ngạc nhiên; pop Khỉ vui; pop táo; click nút THEO DÕI. Tối đa 3 mỗi 10 giây, không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn; tỏi theo bản duyệt 15/12 (toi.py); cảnh chỉ scene_palette; sơ đồ ≤ 4 màu nhận diện trên nền #0B3D91; chữ là phần tử chữ thật có tấm nền; khung 0 tương phản mạnh. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá ≤ 5 từ/dòng: 'tỏi nguyên không mùi!', 'không qua miệng!', 'mùi từ đâu?', 'mìn hai ngăn', 'vỡ vách, bùng mùi!', 'vũ khí tự vệ', 'cắn là nổ!', 'vào máu', 'thở ra từ phổi', 'cả ngày sau!', 'đập rồi chờ', 'nhai táo sống!', 'nổ khi bị tấn công', 'nổ vào mắt'. Không '=' hay '→'. DSN-A07 SẠCH. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (15 SVG + PNG Khỉ/logo) và ghép đúng ô: vật chính trong vùng an toàn; Khỉ ở góc phải không che vật chính (khung bàn chải dời Khỉ lên trên dấu gạch); chữ trong vùng an toàn; cảnh lớp dưới cùng. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: tỏi, bệnh nhân giản lược, sâu, bàn chải, thớt, táo, hành; không logo, không nhân vật có bản quyền; nút THEO DÕI tự thiết kế; Khỉ và logo của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính, không khung nào dài quá 5 s mà không đổi; mọi khung có chuyển động lớp (sóng mùi nhấp nháy, hơi thở bay, chấm nảy, vách nhấp nháy, sâu bò, mạch máu nét đứt trôi, phổi phồng, đồng hồ quay, giọt nước mắt rơi). Câu hỏi chính trước giây 8; tự vệ ~30%, con người ~50%, mẹo 1/3 cuối; ngắt 1 s trước câu nối. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: tép tỏi cùng thiết kế ở khung 0, đất, khung kết (vòng về khung 0: tép nằm yên); mặt cắt giữ nguyên qua S02-01 → S02-02 (nguyên → vỡ vách); cơ thể → phổi đi dưới lên; cảnh tép yên giữ nguyên qua khoảng ngắt. Chuyện ống thông ở câu móc được giải ở S04-03. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-03-a:tham-hoi, S03-02-a:ngac-nhien, S04-03-a:vui-mung) và có mặt ở cảnh kết S05-06-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
