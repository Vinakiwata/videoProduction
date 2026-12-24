# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** cu-khong-dao-mat
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-23T22:29:47+07:00 · **Chốt:** 2026-12-23T22:29:49+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:241fa39e8009` |
| `01_script/script.yaml` | `62b351e0b7afea88` |
| `00_brief/brief.yaml` | `64660a3d818669ac` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 19 đoạn kịch bản đều được phủ kín bởi 21 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 21 khung, 22 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 22 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 22 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 4 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 21 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Đã xem storyboard.png (21 khung): mỗi khung một focal; khung có cảnh toàn khung lấy cảnh làm focal (vd. S04-01 đốt sống phóng to), S01-01 focal là ô X quang hai ống mắt đặt dưới mặt cú, S01-02 mũi tên bị gạch, S01-03 cung 270°. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời: S01-01 ống mắt đúng 'hai cái ống'; S01-02 mũi tên trái phải bị gạch đúng 'không đảo mắt'; S01-03 cung 270° vẽ ra lúc 0,25 khung khi nói 'quay cả cái đầu'; S01-04 tách đúng chỗ 'Bí mật của cú nằm trong xương cổ'; S03-03 tách ở 'tìm ra bốn mẹo'; S04-01..04 mỗi mẹo một hình, nhãn đánh số khớp lời 'Một:', 'Hai:'…; S05-04 teaser khỉ đít đỏ. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 4 SFX có lý do: whoosh khung 0 (không im lặng mở đầu); click khi nhãn 'Johns Hopkins, 2013' hiện; pop khi nhãn tập sau hiện; pop khi nút THEO DÕI hiện. Không SFX nào đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Theo style đã duyệt của loạt (giống tập #20): cảnh có khối dùng scene_palette (≤ 16 màu), mũi tên, cung 270° và ô X quang nhỏ A-SO-NHO ở khung đầu dùng màu nhận diện (xanh, trắng, vàng), chữ trên tấm nền xanh đậm. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là nhãn ngắn ≤ 5 từ: 'mắt hình ống?', '270°', 'nặng 5% cơ thể', '7 đốt và 14 đốt', '1. lỗ rộng gấp 10', 'Tập sau: khỉ đít đỏ'; không chép câu lời. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Asset vẽ được bằng SVG: cú, hộp sọ, đốt sống, mạch máu, cân, đồng cỏ; mô tả ghi rõ màu và chi tiết (vòng xương vàng quanh ống mắt, động mạch vào ở đốt 12 có đoạn chùng). |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Không dùng ảnh hay poster bản quyền của nhóm Johns Hopkins; mọi hình tự vẽ; Khỉ là linh vật kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Khung dài nhất S05-01 4,6 s, S04-01 4,4 s, S04-02 4,2 s là cảnh có chuyển động riêng (đầu cú quay, động mạch lắc trong lỗ, chấm máu chạy) sẽ khai ở 06; các khung khác 2,1–4,0 s. Không khung > 5 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: cảnh A-CU-DEM dùng ở móc (S01-01, S01-03) và chốt (S05-01) cùng bố cục; A-COT-SONG dùng ở S01-04-b, S03-02, S04-02 để người xem nhận ra 'xương cổ' đã hứa; A-XQUANG giữ nguyên qua S03-03-a/b, chỉ đổi nhãn; ở S03-03-b Khỉ đặt góc dưới trái để không che vòng số 2. Cung 270° đặt tâm trùng đầu cú (ô x 20–80%, y 17,5–51%) để bao quanh đầu. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 2 lần (S03-03-b:ngac-nhien, S05-01-a:vui-mung) và có mặt ở cảnh kết S05-05-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
