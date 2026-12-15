# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** buou-lac-da
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-15T10:25:03+07:00 · **Chốt:** 2026-12-15T10:25:04+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:283ec41f5abf` |
| `01_script/script.yaml` | `e8e4325378f7ad02` |
| `00_brief/brief.yaml` | `b0a26acdaef23710` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 16 đoạn kịch bản đều được phủ kín bởi 17 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 17 khung, 21 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 18 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 18 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 10 tiếng động, dày nhất 4 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 17 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 16 SVG thật + 4 PNG linh vật (/tmp/ld/c1–c2.png), 17 khung, mỗi khung một điểm nhìn chính: lạc đà to với bướu soi rỗng và giọt nước gạch chéo (móc), lạc đà dưới nắng, dấu hỏi + Khỉ, dạ dày gạch chéo, bướu toàn mỡ, bướu xẹp, ốc đảo + cột nước, giọt máu + Khỉ, hồng cầu tròn/bầu dục, mạch máu, hồng cầu tròn vỡ trên cảnh ốc đảo, hồng cầu phồng, bướu kho mỡ, giọt nước nhỏ, hoàng hôn + Khỉ, gấu Bắc Cực, màn kết. Sửa khi tự soát: vòng soi đặt đúng vào bướu, giọt máu đổi màu thuộc bảng cảnh, thêm hình hồng cầu vỡ cho câu 'vỡ', rút chữ cho đủ thời gian đọc. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: bướu chứa mỡ, xẹp khi đói (SRC1, SRC5); từng nghĩ nước ở dạ dày, hồng cầu phồng gấp đôi (SRC2); hồng cầu bầu dục trôi khi mất nước, thú khác vỡ (SRC3); ~100 lít/10 phút, hồng cầu người hình đĩa (SRC4); mỡ sinh chút nước (SRC6). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | SFX gắn hành động: whoosh nhẹ khung 0; pop chữ 'không uống'; pop Khỉ thắc mắc; click 'dạ dày? sai!'; pop '100 lít'; whoosh đẩy vào giọt máu; click hồng cầu vỡ; pop hồng cầu phồng; pop Khỉ vui; click nút THEO DÕI. Không quá 5 trong 10 giây. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: mọi lạc đà dùng chung camel() theo bản duyệt 15/12; sa mạc dùng chung desert(); hồng cầu dùng chung cell_round()/cell_oval(); sơ đồ ≤ 4 màu; tối đa 2 sơ đồ liền nhau (S02-01/02, S04-01/02). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá ≤ 5 từ: khung 0 'không một giọt nước!' 80 px; còn lại 72 px, nhãn loạt 48 px; không '=' hay '→'; mọi chữ có tấm nền, trong vùng an toàn (DSN-A05/A07/A08 đạt). |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động: lạc đà nhấp nhô/bước, vòng soi chạy, giọt gạch chéo nảy, hơi nóng bốc, dấu hỏi nhảy, dạ dày nhấp nhô, bọt mỡ trôi, cột nước nhấp nháy, giọt máu nảy, hồng cầu tròn/bầu dục nhấp nhô, hồng cầu bầu dục trôi qua mạch, hồng cầu vỡ văng mảnh, hồng cầu phồng đập, bướu sáng, mũi tên năng lượng chạy, giọt nước nhỏ rơi, mặt trời nhấp nháy. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Thiết kế gốc: lạc đà, ốc đảo, gấu, sơ đồ đều tự vẽ; linh vật của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính (~44 s), 17 khung, đổi hình mỗi 2–4 s; bằng chứng hình ở khung 0 (bướu soi rỗng); câu hỏi chính ~5 s; giọng sẽ nhanh hơn 15%. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: lạc đà luôn quay phải trong cùng sa mạc; khung chốt dùng lạc đà lúc hoàng hôn với Khỉ vui, quay về câu móc. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-02-b:tham-hoi, S03-03-a:ngac-nhien, S05-01-a:vui-mung) và có mặt ở cảnh kết S05-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
