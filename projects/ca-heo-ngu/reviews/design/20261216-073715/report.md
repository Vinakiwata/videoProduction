# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** ca-heo-ngu
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-16T07:37:15+07:00 · **Chốt:** 2026-12-16T07:37:16+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:83e66087c7a8` |
| `01_script/script.yaml` | `2c9d14b7d10403d9` |
| `00_brief/brief.yaml` | `44d1b0a9b7d279a0` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 15 đoạn kịch bản đều được phủ kín bởi 15 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 15 khung, 18 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 15 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 15 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 6 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 15 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng SVG thật + PNG linh vật (/tmp/ch/c1.png, c2.png) cả 15 khung, mỗi khung một điểm nhìn: khung 0 cá heo xám to trên biển xanh đậm, chữ 'ngủ say là chết!' 80 px, nhãn 'Động vật kỳ lạ #15'; cá heo phát sóng âm + Khỉ thắc mắc; đồng hồ tám tiếng; bãi cát gạch chéo; cận mặt một mắt nhắm một mắt mở + Khỉ ngạc nhiên; não chia đôi; cá heo mắt mở canh cá mập xa; não đổi ca; xe khách hai tài xế; ngoi thở phun nước; mẹ con + Khỉ vui; cá heo dưới trăng (2 khung, có khoảng ngắt); hồng hạc xám; màn kết. Không quá 2 sơ đồ liền nhau (S02-01 riêng; S04-01 và S04-03 xen cảnh S04-02). |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng nguồn: tự điều khiển hơi thở, cần ~8 giờ ngủ (SRC1); canh gác bằng sóng âm 15 ngày (SRC2); một mắt nhắm một mắt mở, nửa não ngủ nửa thức, mỗi nửa ~4 giờ (SRC3); mắt mở nối nửa thức, canh kẻ săn mồi (SRC4); cá heo con ngủ khi mẹ bơi (SRC5). Hồng hạc vẽ xám đúng câu nối 'sinh ra không hề màu hồng'. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 6 SFX gắn hành động: whoosh nhẹ khung 0; pop Khỉ thắc mắc; click bãi cát gạch chéo; pop Khỉ ngạc nhiên; pop Khỉ vui; click nút THEO DÕI. Tối đa 3 mỗi 10 giây, không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn; cá heo theo bản duyệt 16/12 (ca_heo.py); cảnh chỉ scene_palette; sơ đồ ≤ 4 màu nhận diện trên nền #0B3D91; chữ là phần tử chữ thật có tấm nền; khung 0 tương phản mạnh. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá ≤ 5 từ/dòng: 'ngủ say là chết!', 'ngủ lúc nào?', 'cần ngủ 8 tiếng', 'lên bờ? không!', 'một mắt mở!', 'nửa não ngủ', 'mắt canh chừng', 'đổi ca!', 'thay nhau cầm lái', 'nhớ để thở', 'mẹ kéo con đi', 'nửa ngủ, nửa thức', 'hồng hạc!'. Không '=' hay '→'. DSN-A07 SẠCH. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (13 SVG + PNG Khỉ/logo) và ghép đúng ô: vật chính trong vùng an toàn; Khỉ ở góc phải không che vật chính; chữ trong vùng an toàn; cảnh lớp dưới cùng. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: cá heo, cá mập bóng mờ, xe khách, hồng hạc; không logo, không nhân vật có bản quyền; nút THEO DÕI tự thiết kế; Khỉ và logo của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính, không khung nào dài quá 5 s mà không đổi; mọi khung có chuyển động lớp (cá heo bơi, bong bóng nổi, sóng âm chớp, sóng não trôi, gạch chéo nhấp nháy, mắt chớp, cá mập lướt, xe rung, nước phun, đường nước trôi, sao lấp lánh). Câu hỏi chính trước giây 8; manh mối ~30%, cơ chế ~38–55%, lời giải ví dụ lái xe 1/3 cuối; ngắt 1 s trước câu nối. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: cá heo cùng thiết kế ở mọi cảnh; não chia đôi giữ nguyên bố cục qua S04-01 → S04-03 (đổi màu khi đổi ca); cảnh trăng giữ nguyên qua khoảng ngắt; câu kết vòng về câu móc (không ngủ say). |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-02-a:tham-hoi, S03-01-a:ngac-nhien, S05-03-a:vui-mung) và có mặt ở cảnh kết S05-07-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
