# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** chim-bay-khong-nghi
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-15T08:47:49+07:00 · **Chốt:** 2026-12-15T08:47:51+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:d30a579fefeb` |
| `01_script/script.yaml` | `6523d4f6326f1044` |
| `00_brief/brief.yaml` | `22f8d576e98015fb` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 17 đoạn kịch bản đều được phủ kín bởi 17 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 17 khung, 19 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 18 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 18 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 7 tiếng động, dày nhất 3 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 17 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 15 SVG thật + 4 PNG linh vật (/tmp/cb/c1–c2.png), 17 khung, mỗi khung một điểm nhìn chính: chim bay to + đường bay chạy (móc), chim non trên bãi bùn, lịch 11 ô + Khỉ, biển không đảo, chân không màng trên mặt nước, chim ăn giun, trạm ra đa, kính lúp soi + Khỉ, mỡ hơn nửa thân, nội tạng co, ngực sáng, bản đồ + thanh nhiên liệu, cân 485/215, nội tạng mọc lại, chim bay + Khỉ vui, lạc đà, màn kết. Đã sửa khi tự soát: sơ đồ nội tạng quá nhỏ (phóng gấp đôi), mũi tên hình chữ X dễ hiểu là 'không' (đổi mũi tên chỉ vào trong), vạch mỡ đặt đúng giữa thân, bỏ chữ '?' vẽ trong SVG lạc đà. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: 13.560 km, 5 tháng tuổi, 11 ngày (SRC1); không nghỉ được trên nước, không màng chân (SRC2, SRC5); trạm ra đa 1998, mề/gan/thận/ruột teo, giữ tim và cơ ngực, mỡ tới 55%, nội tạng mọc lại (SRC3); 485 → 215 g trung bình (SRC4). Không vẽ xác chim. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | SFX gắn hành động: whoosh nhẹ khung 0; pop chữ 5 tháng; pop Khỉ thắc mắc; click chữ 'đậu trên biển? không!'; pop Khỉ ngạc nhiên; pop Khỉ vui; click nút THEO DÕI. Không quá 5 trong 10 giây. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: mọi chim dùng chung godwit_stand()/godwit_fly() theo bản chủ dự án duyệt 15/12; trời biển dùng chung sky_sea(); sơ đồ ≤ 4 màu; xen kẽ sơ đồ và cảnh, tối đa 2 sơ đồ liền nhau (S04-01/02, S04-04/05). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá ≤ 5 từ: khung 0 '13.560 km không đáp!' 80 px; còn lại 72 px, nhãn loạt 48 px; không '=' hay '→'; mọi chữ có tấm nền, trong vùng an toàn (DSN-A05/A07/A08 đạt). |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động: chim vỗ cánh (hai lớp cánh đổi pha 0,5 s) và nhấp nhô, đường bay chạy, mây trôi, sóng lấp lánh, lịch rung, gợn nước toả, giun ngoe nguẩy, đàn chim bay ngang, kính lúp lướt, ngực đập, mỡ nhấp nhô, nội tạng co giãn, chấm bay dọc bản đồ, đĩa cân nhấp nhô, mặt trời nhấp nháy. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Thiết kế gốc: chim, bãi bùn, trạm ra đa, bàn nghiên cứu, lạc đà, sơ đồ đều tự vẽ; linh vật của kênh; không người thật, thương hiệu hay cảnh bạo lực. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 4,58 âm tiết/giây (~66 s), 17 khung, đổi hình mỗi 2–5 s; bằng chứng hình ở khung 0 (chim bay + đường bay chạy ngay); câu hỏi chính ~7,5 s; cơ chế 'mỡ' từ khung S04-01 (~50%). |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: chim luôn quay phải, đường bay đi từ dưới trái lên phải; khung chốt S05-02 dùng lại cảnh khung 0 với Khỉ vui, khép vòng câu móc. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-03-a:tham-hoi, S03-03-a:ngac-nhien, S05-02-a:vui-mung) và có mặt ở cảnh kết S05-04-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
