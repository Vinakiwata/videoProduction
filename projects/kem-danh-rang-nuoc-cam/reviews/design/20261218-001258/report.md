# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** kem-danh-rang-nuoc-cam
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-18T00:12:58+07:00 · **Chốt:** 2026-12-18T00:13:00+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:7eb278048e5c` |
| `01_script/script.yaml` | `c767f228585721cb` |
| `00_brief/brief.yaml` | `20b2424799f457a6` |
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
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 5 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 21 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Ghép thử 21 khung bằng SVG thật: mỗi khung một vật chính lớn trong vùng an toàn (cốc nước cam nhăn mặt ở khung 0, chùm bọt ở S01-02, lưỡi và hai núm vặn ở S01-04, nụ vị giác ở S02-01, tế bào ngọt/đắng ở S02, cân hai đĩa ở S03-03/04, chiếc răng ở S05-02); Khỉ đặt ở góc không che vật chính. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời: S01-04 núm ngọt vặn nhỏ, núm đắng vặn to; S02-02 bọt bám tế bào ngọt mờ đi; S02-03 lớp màng kem bị bọt cuốn; S02-04 tế bào đắng sáng rực với giọt cam; S03-02 não giữa đường và chai độc; S03-03 ngọt nặng đè đắng; S03-04 cân lật; S04-01 cốc thí nghiệm và đồng hồ; S04-02 hai cốc mũi tên ngược chiều; S05-01 đồng hồ và cốc cam trước bàn chải. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | pop khung 0, pop ở Khỉ thắc mắc và Khỉ ngạc nhiên, pop ở 'bưởi cũng vậy'; click nút theo dõi. DSN-A09 đạt. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Phẳng có khối bằng gradient trong scene_palette, nét tròn, chữ thật trên tấm nền xanh đậm, nhãn loạt 'Vị giác kỳ lạ #8', Khỉ 3 lần (thắc mắc, ngạc nhiên, đọc sách) + logo kết. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là từ khoá 2–6 từ ('ngọt giảm, đắng tăng', 'cân bị lật ngược', 'uống trước, chờ một giờ'); khung 0 'nước cam hoá đắng?' nói trọn ý khi tắt tiếng. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi cảnh là SVG sinh bằng canh.py, chuyển động lớp bob/pulse/twinkle/rotate (bọt bay, giọt rơi, lớp màng trôi, kim đồng hồ quay, bông tuyết xoay). |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Hình tự vẽ; tuýp kem không nhãn hiệu, không logo hãng nào; mặt người là hình hoạt hình đơn giản. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Mỗi đoạn là một khung mới (21 khung trong ~66 s), mỗi khung có lớp chuyển động; không khung tĩnh > 5 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Cùng hàm cho cốc cam, bọt, lưỡi, tế bào và cân; màu cố định: ngọt là cam, đắng là xanh lá trong mọi khung; hai không gian: bồn rửa mặt cho đồ thật, nền tối cho lưỡi và sơ đồ. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-03-a:tham-hoi, S03-01-a:ngac-nhien, S04-02-a:doc-sach) và có mặt ở cảnh kết S05-06-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
