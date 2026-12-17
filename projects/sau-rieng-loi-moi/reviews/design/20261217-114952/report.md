# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** sau-rieng-loi-moi
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-17T11:49:52+07:00 · **Chốt:** 2026-12-17T11:49:54+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:3bfbbd9c4fcf` |
| `01_script/script.yaml` | `6b88037cc213bdd0` |
| `00_brief/brief.yaml` | `fb70e385b1c0309c` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 26 đoạn kịch bản đều được phủ kín bởi 26 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 26 khung, 30 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 26 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 26 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 8 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 26 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Ghép đủ 26 khung bằng hình thật (/tmp/sr_c1.png, /tmp/sr_c2.png, rồi ghép lại các khung đã sửa). Mỗi khung có một vật chính lớn nhất: quả rơi dưới gốc (S01-01), biển cấm (S01-02), quả bổ dọc + dấu hỏi (S01-03), kính lúp gen (S02-01/02), hai chuỗi gen dưới hai cây (S02-03), vòng mùi (S03-01), voi đánh hơi (S03-02, S04-02), chuông đỏ (S04-01), quả cam nứt trên cây (S05), làn mùi lớn/nhỏ (S06), kính lúp rãnh gai (S07-01), củ sắn (S08-03). |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Đối chiếu từng khung với lời: vỏ sầu riêng chín xanh vàng ngả nâu, gai nâu (đã sửa từ màu be); bổ dọc thấy bốn múi vàng trong ngăn trắng (đã sửa, bản đầu trông như tổ trứng); loài rừng nứt năm mảnh trên cành, cơm đỏ, dấu X không mùi đúng SRC4; Monthong làn mùi nhỏ, Musang King làn mùi lớn đúng SRC2; củ sắn đặt trên nền sáng, có vết cắn lộ ruột trắng (đã sửa, bản đầu trông như thuyền rồi lẫn vào nền nâu). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | SFX: whoosh khung 0 (làn mùi bay), pop Khỉ S01-03, pop 'giải mã gen' S02-01, pop hạt nảy mầm S03-03, pop 'sầu riêng không mùi' S05-01, pop Khỉ S05-02 và S07-02, click nút theo dõi; mỗi âm gắn với lúc hình mới vào, không quá 5 âm trong 10 s. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Phẳng có khối, cùng phong cách các tập trước: vỏ quả gradient tâm sáng, gai chóp có mặt sáng/tối, múi gradient vàng cam, thân voi gradient xám; rừng có thân cây và tán xếp lớp. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá 2–5 từ; câu móc rút thành 'không dành cho bạn' để vừa 2 dòng 80 px (DSN-A07 SẠCH). |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | SVG từ canh.py/sr.py; chuyển động lớp bob/pulse/twinkle, camera zoom_in/zoom_out/zoom_through đều có trong bộ dựng. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình vẽ gốc; biển cấm là biểu tượng chung tự vẽ, không phải biển thật của cơ quan nào; Khỉ là linh vật kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 chuyển động ngay (làn mùi bay, máy quay phóng). Đoạn dài nhất S08-01 ~5,7 s có làn mùi bay, voi và người nhún; các khung khác ≤ 4,6 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Cùng một quả sầu riêng (sr.py) và cùng một khu rừng xuyên suốt; zoom_through từ quả rơi vào kính lúp ở S02-01; làn mùi là ký hiệu thống nhất cho độ nồng ở mọi cảnh (bay xa, so giống, thang chín). |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-03-a:tham-hoi, S05-02-a:ngac-nhien, S07-02-a:vui-mung) và có mặt ở cảnh kết S08-04-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
