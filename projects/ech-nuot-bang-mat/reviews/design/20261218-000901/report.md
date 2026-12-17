# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** ech-nuot-bang-mat
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-18T00:09:01+07:00 · **Chốt:** 2026-12-18T00:09:03+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:cc7f9fc114fe` |
| `01_script/script.yaml` | `288609432a74fad6` |
| `00_brief/brief.yaml` | `8f6a343f319079ff` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 22 đoạn kịch bản đều được phủ kín bởi 22 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 22 khung, 26 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 22 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 22 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 6 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 22 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Ghép thử 22 khung bằng SVG thật: mỗi khung một vật chính lớn trong vùng an toàn (ếch ngậm dế ở khung 0, đầu ếch phóng to ở S01-02, mặt cắt đầu ở S01-04 và S03, sọ nhìn từ trên ở S03-01, phim X quang ở S03-04, ếch nhìn thẳng ở S03-06, vạch đếm ở S04-04); trăng ở cảnh cú hạ xuống để không nằm sau chữ. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời: S01-02 mắt tụt có mũi tên xuống; S01-04 nhãn cầu ép lên con dế, mũi tên về họng; S02-01 răng chỉ ở hàm trên; S02-03 lưỡi đẩy dế kẹt; S03-01 hốc mắt rỗng không xương; S03-02 màng mỏng dưới nhãn cầu; S03-03 cơ đỏ kéo mắt; S03-06 hai mắt tụt so le; S04-02 sách cũ hình con cóc; S04-03 ếch và ổ khoá; S04-04 năm vạch so với chín vạch. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | pop khung 0, pop ở 3 lần Khỉ, pop ở kết quả thí nghiệm; click nút theo dõi. DSN-A09 đạt. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Phẳng có khối bằng gradient trong scene_palette, nét tròn, chữ thật trên tấm nền xanh đậm, nhãn loạt 'Động vật kỳ lạ #20', Khỉ 3 lần (thắc mắc, ngạc nhiên, vui) + logo kết. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là từ khoá 1–5 từ ('mắt tụt vào đầu', 'không có xương ngăn', 'nuốt gần gấp đôi'); khung 0 'nuốt mồi bằng mắt' nói trọn ý khi tắt tiếng. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi cảnh là SVG sinh bằng canh.py; mắt là lớp riêng chuyển động bob dọc (tụt xuống, trồi lên), mũi tên, lưỡi, vạch đếm chuyển động theo lớp. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Hình tự vẽ; ếch đồng thật, không dùng nhân vật ếch hoạt hình có bản quyền; không logo. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Mỗi đoạn là một khung mới (22 khung trong ~65 s), mỗi khung có lớp chuyển động; không khung tĩnh > 5 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Cùng hàm ech()/ech_mat() cho mọi ếch ở bờ ao, cùng dau_cat() cho mọi mặt cắt (quay phải, họng bên trái); hai không gian cố định: bờ ao cho ếch thật, nền tối cho mặt cắt và sơ đồ. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-03-a:tham-hoi, S04-01-a:ngac-nhien, S05-01-a:vui-mung) và có mặt ở cảnh kết S05-05-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
