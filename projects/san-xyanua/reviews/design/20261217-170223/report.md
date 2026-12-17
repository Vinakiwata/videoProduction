# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** san-xyanua
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-17T17:02:23+07:00 · **Chốt:** 2026-12-17T17:02:26+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:ba692c917518` |
| `01_script/script.yaml` | `6fbcf2ade03aa6a6` |
| `00_brief/brief.yaml` | `9fd66058657dc6c8` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 21 đoạn kịch bản đều được phủ kín bởi 21 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 21 khung, 25 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 21 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 21 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 7 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 21 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Ghép đủ 20 khung bằng hình thật (/tmp/sx_c1.png, /tmp/sx_c2.png, rồi ghép lại 3 khung đã sửa). Mỗi khung có một vật chính lớn nhất: rổ sắn luộc và củ sống bẻ đôi (S01-01), chữ thập cấp cứu (S01-02), mâm cơm (S01-03), ổ khoá (S01-04), két hai ngăn (S02, S03-01/02), chuột cắn (S03-03), củ đang bóc (S04-01), chậu ngâm (S04-02), nồi mở vung (S04-03), cột lá cao (S05-01), mặt nhăn đắng (S05-03), biển y tế (S06-01), rau mùi (S06-04). |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Đối chiếu từng khung với lời: két hai ngăn có túi vàng (linamarin) ở giữa và men xanh lam ở thành, đúng SRC3 (men ở thành tế bào); vỡ ra thì men bám hạt vàng và sinh khí; nồi mở vung có khí bay khỏi nồi. Đã sửa: khúc sắn luộc trông như bánh phồng, nay là khúc tròn có lõi xơ; củ sống mảnh như xì gà, nay mập hơn; lưỡi như cái bát, nay là mặt nhăn vì đắng; củ đang bóc trông như đĩa bay, nay nửa bóc nửa còn vỏ với dải vỏ cuộn; hai cột lá/củ không có ký hiệu, nay có lá trên cột cao và khúc củ trên cột thấp màu cam, dời vào vùng an toàn; củ sống khung 0 dời khỏi cột nút bên phải. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | SFX: whoosh khung 0 (khí bay), pop Khỉ S01-03, pop 'mìn hai ngăn' S02-01, pop 'sinh khí' S03-02, pop Khỉ S04-03 và S05-01, click nút theo dõi; mỗi âm gắn với lúc hình mới vào. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Phẳng có khối như các tập trước: vỏ sắn gradient nâu có vằn, ruột gradient trắng–cát, thành tế bào gradient xanh, nồi gradient xám; bếp quê có cửa sổ và mặt bàn gỗ. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là từ khoá 2–5 từ; chữ khung 0 'sắn, củ mì sinh ra xyanua' gọi cả tên Bắc và Nam, nói trọn ý khi tắt tiếng (2 dòng 80 px, DSN-A07 SẠCH); ba bước đánh số '1.', '2.', '3.' dễ nhớ để chia sẻ. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | SVG từ canh.py; chuyển động lớp bob/pulse/twinkle/rotate, camera zoom_in và zoom_through vào két hai ngăn đều có trong bộ dựng. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình vẽ gốc; chữ thập đỏ chỉ là biểu tượng cấp cứu chung, chữ thập trạm y tế màu xanh lá; Khỉ là linh vật kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 chuyển động ngay (khí xám và hơi nước bay, máy quay phóng). Đoạn dài nhất S01-02, S02-01 ~3,8 s có chuyển động (vòng xoáy quay, két nhún); không khung nào quá 4 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Cùng một kiểu củ và khúc sắn (canh.py) xuyên suốt, cùng gian bếp; két hai ngăn giữ nguyên vị trí qua 5 khung liền S02-01→S03-02; nồi mở vung lặp lại ở S04-03 và S06-02 để khép ý. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-03-a:tham-hoi, S04-03-a:vui-mung, S05-01-a:ngac-nhien) và có mặt ở cảnh kết S06-05-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
