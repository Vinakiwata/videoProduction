# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** ha-ma-mo-hoi-do
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-10T20:28:34+07:00 · **Chốt:** 2026-12-10T20:28:36+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:d8d12a1e008a` |
| `01_script/script.yaml` | `95d4cee163a84e81` |
| `00_brief/brief.yaml` | `3742816006a09885` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 17 đoạn kịch bản đều được phủ kín bởi 17 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 17 khung, 21 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 19 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 19 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 5 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 17 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 17 SVG thật + 4 PNG linh vật (/tmp/hm/c1–c2.png) đủ 17 khung, mỗi khung một điểm nhìn chính: hà mã đỏ loáng (móc), cận mặt giọt đỏ, hà mã dưới sông, nắng gắt, hai hà mã đực há miệng, vết xước + câu hỏi, lau bằng gạc, ba giọt đổi màu, hai lọ màu, giải hai bí ẩn, tia nắng bị lớp đỏ chặn, đĩa vi khuẩn, vết xước phủ đỏ, câu chốt, lời mời, cá mập Greenland, màn kết. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: huyền thoại mồ hôi máu (SRC2, SRC3); da trần dễ cháy nắng (SRC3); đánh nhau dữ, vết thương thường không nhiễm trùng (SRC4); lau bằng gạc (SRC1, SRC5); trong suốt → đỏ → nâu (SRC1, SRC4); hai chất màu (SRC1); chặn tia cực tím (SRC2, SRC5); ngăn vi khuẩn (SRC2, SRC4); cá mập Greenland (SRC6). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 5 SFX, mỗi cái gắn hành động: whoosh khung móc lúc lời vào; pop Khỉ thắc mắc S02-04 ('Vì sao?'); pop Khỉ ngạc nhiên S03-04 ('giải luôn cả hai bí ẩn'); pop Khỉ vui S05-01; click nút THEO DÕI. Không quá 5 trong 10 giây, không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn, bóng nhẹ; mọi con hà mã dùng chung hàm hippo() theo bản chủ dự án duyệt (hà mã há miệng dùng hippo_open() cùng màu và tỉ lệ); cây keo, sông dùng chung africa_bg()/river(); sơ đồ ≤ 4 màu; không quá 2 sơ đồ liền nhau (S03-02 đứng riêng, S04-01+S04-02 rồi cảnh). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá, khung 0 theo luật: 'mồ hôi đỏ như máu!' 4 từ 80 px; các chữ khác ≤ 5 từ ở 72 px, nhãn loạt 48 px; không ký hiệu (bỏ '='); mọi chữ trên tấm nền xanh đậm, trong vùng an toàn (DSN-A05/A07/A08 đạt). |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (12 cảnh _src/canh.py + hama.py, 5 hình ve_hinh.py + 4 PNG) và ghép đúng ô; chuyển động: hà mã nhấp nhô, hai hà mã đực lao vào nhau (bob 18/10, 0,9 s), tay người chăm thú lau qua lại, đồng hồ quay, tia nắng rơi liên tục, vi khuẩn nhấp nháy, cá mập lượn; sơ đồ vào scale_in 0,3 s. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: hà mã, cây keo, vườn thú, lọ thí nghiệm, đĩa vi khuẩn, cá mập, nút THEO DÕI tự vẽ; linh vật của kênh; không người thật, không thương hiệu, không cảnh máu me. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 4,58 âm tiết/giây (tổng khoảng 61,9 s), 17 khung, đổi hình mỗi 2,5–4,4 s; bằng chứng hình ở giây 2 (cận mặt giọt đỏ); câu hỏi móc 'Vì sao?' ~18,7 s, 'giải luôn cả hai bí ẩn' ~33,4 s, lời mời ~52,7 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một con hà mã xuyên suốt (bờ sông → sông → vườn thú → câu chốt cùng bờ sông khung 0, khép vòng), một bạn nhỏ tóc búi; mạch nhân quả một chiều: hai bí ẩn → lấy mẫu → hai chất màu → lời giải khớp từng bí ẩn. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S02-04-a:tham-hoi, S03-04-a:ngac-nhien, S05-01-a:vui-mung) và có mặt ở cảnh kết S05-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
