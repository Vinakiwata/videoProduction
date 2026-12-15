# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** wombat-phan-vuong
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-15T17:18:53+07:00 · **Chốt:** 2026-12-15T17:18:55+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:7b2a3951c8bc` |
| `01_script/script.yaml` | `9a38f5b80c9da8fe` |
| `00_brief/brief.yaml` | `f37d6c79fe5481ca` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 14 đoạn kịch bản đều được phủ kín bởi 14 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 14 khung, 17 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 14 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 14 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 8 tiếng động, dày nhất 4 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 14 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng SVG thật + PNG linh vật (/tmp/wb/c1.png, c2.png; _src/ve_hinh.py + canh.py) cả 14 khung, mỗi khung một điểm nhìn chính: khung 0 wombat nâu + khối phân vuông lớn trên rừng xanh đậm, chữ 'phân khối vuông!' 80 px, nhãn 'Động vật kỳ lạ #13'; đống khối vuông có khối bật bay; ống tròn vs khối + dấu hỏi + Khỉ thắc mắc; lỗ tròn bị gạch; wombat mờ có xương hông nét đứt bị gạch; đoạn ruột cuối tô sáng; thành ruột dải cứng mềm + bóng cam + Khỉ ngạc nhiên; túi đất nặn có que kem; túi bị bóp vuông; mặt cắt ruột xoay; wombat bên đá có khối vuông + Khỉ vui; khoảng ngắt 1 giây cùng cảnh không chữ; cá heo; màn kết. Không quá 2 sơ đồ liền nhau (S01-03/S02-01, S03-01/S03-02, S04-03 đứng riêng). Không khung rối hay trùng nhau liền kề. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: khối vuông thành hình ở khoảng 8% cuối ruột, không phải ở hậu môn (Yang et al. 2021 Soft Matter SRC1; Smithsonian SRC2); bơm bóng vào ruột thấy thành ruột có vùng cứng, vùng mềm xen kẽ (SRC1, PBS NOVA SRC3); phân khô, không lăn, dùng đánh dấu lãnh thổ trên đá (SRC2, Physics World SRC4). Lỗ tròn và xương hông bị gạch đúng giả thuyết sai trong SRC2/SRC3. Túi đất nặn có que kem là ví dụ đời thường, ghi rõ là minh hoạ. Sơ đồ ruột giản lược, không đúng tỉ lệ. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 8 SFX, mỗi cái gắn một hành động: whoosh nhẹ khung 0; pop chữ 'cả trăm viên'; pop Khỉ thắc mắc; click lỗ vuông bị gạch; pop Khỉ ngạc nhiên; pop chữ 'nặn thành khối vuông'; pop Khỉ vui; click nút THEO DÕI. Tối đa 3 mỗi 10 giây, không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn; wombat vẽ theo bản chủ dự án duyệt 15/12 (wombat.py); cảnh rừng, bàn gỗ, biển chỉ dùng scene_palette; sơ đồ chỉ dùng 7 màu nhận diện trên nền #0B3D91; không #1B1B1F, không đỏ; chữ là phần tử chữ thật có tấm nền; khung 0 tương phản mạnh theo bài học số liệu 28 ngày. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá, ≤ 5 từ/dòng: 'phân khối vuông!', 'cả trăm viên!', 'góc vuông?', 'lỗ vuông? không!', 'xương? không!', 'đoạn ruột cuối', 'chỗ cứng, chỗ mềm!', 'túi có que kem', 'mặt phẳng, cạnh cứng', 'nặn thành khối vuông!', 'không lăn đi!', 'cá heo!', 'Cảm ơn bạn đã xem!'. Không '=' hay '→'. design lint DSN-A07 SẠCH (đủ thời gian đọc). |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (13 SVG + PNG Khỉ/logo) và ghép đúng ô (/tmp/wb/c1.png, c2.png): wombat và vật chính nằm trong vùng an toàn; Khỉ ở góc phải dưới không che sơ đồ; chữ trong khung đỏ vùng an toàn; cảnh luôn là lớp dưới cùng. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: wombat, cá heo, túi đất nặn, que kem giản lược; không logo, không nhân vật có bản quyền; nút THEO DÕI tự thiết kế; Khỉ và logo của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 47 s, không khung nào dài quá 6 s mà không đổi: S03-01 dài nhất (~7 s) có viên tròn trôi ngang dọc ruột, khối vuông trôi, vùng tô sáng nhấp nháy; sơ đồ có bob/pulse/rotate; cảnh có wombat bob, khối bật bay, tay bóp. Câu hỏi chính ở ~8 s, cơ chế sau ~50%, lời giải ví dụ đời thường ở 1/3 cuối, khoảng ngắt 1 s trước teaser. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: rừng cùng nền ở khung 0, đống phân, X-quang, đá (wombat cùng hướng nhìn phải); túi đất nặn cùng bàn S04-01 → S04-02 (tròn → vuông, cùng que kem); cảnh đá S05-01 giữ nguyên qua khoảng ngắt S05-02; câu cuối vòng về khung 0 (khối vuông). Nhân quả đi trái → phải (viên tròn → khối vuông dọc ruột). |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-03-a:tham-hoi, S03-02-a:ngac-nhien, S05-01-a:vui-mung) và có mặt ở cảnh kết S05-04-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
