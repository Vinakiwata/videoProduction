# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** anh-dem-gop
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-24T22:14:19+07:00 · **Chốt:** 2026-12-24T22:14:21+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:cde4a25c1e3b` |
| `01_script/script.yaml` | `98a1f65cd0785d4c` |
| `00_brief/brief.yaml` | `15bf364e257edf5e` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 16 đoạn kịch bản đều được phủ kín bởi 17 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 17 khung, 19 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 18 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 18 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 4 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 17 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Đã xem storyboard.png (17 khung): mỗi khung một focal là cảnh toàn khung; S01-01 (ảnh bìa) là điện thoại hiện ảnh sáng với chồng ảnh tối phía sau; S05-04 focal là logo. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời: S01-01 chồng ảnh sau điện thoại đúng 'không phải là một tấm ảnh'; S01-02 lưới 15 tấm dồn thành một đúng 'có khi tới mười lăm tấm, rồi gộp thành một'; S01-03 tay rung đúng 'bàn tay đang run'; S02-02 ảnh nhoè hai lớp, S02-03 ảnh tối lấm tấm nhiễu; S03-02 các tấm trượt chồng khít, mảnh có xe bị gạch; S03-03 lớp nhiễu nhạt dần; S04-01 màn hình hiện đường đo rung; S04-02 cầm tay thanh ngắn, trên đá thanh dài; S04-03 tách ở 30% ('nó chụp mười lăm tấm') sang nhãn 4 phút; S05-03 teaser sóng Wi-Fi xuyên tường. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 4 SFX có lý do: whoosh khung 0 (không im lặng mở đầu); click khi nhãn 'xếp khớp, cộng sáng' hiện; pop khi nhãn tập sau hiện; pop khi nút THEO DÕI hiện. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Theo style kênh và luật kín khung: mọi khung là cảnh tràn bốn mép dùng brand + scene_palette (≤ 16 màu) — phố đêm, bàn gỗ trước cửa sổ đêm, đồi sao, phòng có bộ phát Wi-Fi, góc học tập ở màn kết; không khung nào đặt sơ đồ trên nền một màu; chữ trên tấm nền xanh đậm. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là nhãn ngắn ≤ 4 từ: 'không phải 1 tấm?', 'tới 15 tấm', 'lâu = nhoè', 'nhanh = tối', 'nhiễu mờ đi', 'vững = lâu', '4 phút / 1 ảnh'; không chép câu lời. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Asset vẽ được bằng SVG: phố đêm (nhà, cửa sổ, đèn đường, xe), bàn tay cầm điện thoại không logo, khung ảnh trắng chứa phố thu nhỏ, mặt cắt camera với lưới ô cảm biến, ảnh nhoè vẽ hai lớp lệch, hạt nhiễu là chấm màu, tảng đá trên đồi sao, bộ phát Wi-Fi. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Không logo hay giao diện điện thoại thật; không tên chế độ chụp của hãng; không nhân vật bản quyền; Khỉ là linh vật của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Khung dài nhất S01-02 và S03-03 (4,9 s ước tính) là cảnh có chuyển động riêng (lưới ảnh nhấp nháy lần lượt, lớp nhiễu nhạt dần) sẽ khai ở 06; S04-03 5,5 s chia hai khung; không khung > 5 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: A-CHUP-DEM dùng ở móc và chốt (khép vòng); A-NHIEU-TAM rồi A-XEP-KHOP cùng bàn gỗ; A-ANH-NHOE, A-ANH-TOI, A-NHIEU-MO cùng một con phố ở ba trạng thái; A-SAO-TROI giữ qua hai khung S04-03. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 2 lần (S04-01-a:ngac-nhien, S05-01-a:vui-mung) và có mặt ở cảnh kết S05-04-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
