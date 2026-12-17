# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** rau-mui-xa-phong
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-17T23:06:06+07:00 · **Chốt:** 2026-12-17T23:06:08+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:9a5b88885325` |
| `01_script/script.yaml` | `cb7ff1a801e97660` |
| `00_brief/brief.yaml` | `d87f2eeed7cdb383` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 20 đoạn kịch bản đều được phủ kín bởi 20 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 20 khung, 24 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 20 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 20 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 5 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 20 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Ghép thử 20 khung bằng SVG thật: mỗi khung một vật chính lớn trong vùng an toàn (bó rau mùi có bọt ở khung 0, lá + bánh xà phòng ở S01-02, ổ khoá sáng ở S02-03, đĩa vi khuẩn ở S03-02, cối giã ở S05-01); cửa sổ bếp hạ xuống dưới dòng chữ để tấm nền chữ không đè lên. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời: S01-02 lá và xà phòng cùng phân tử; S01-04 hai mũi với hàng ổ khoá khác màu; S02-01 chấm mùi đi từ miệng lên mũi; S02-03 chìa khoá tra vào ổ sáng; S02-04 ADN có một bậc cam; S02-05 thanh mùi thơm che thanh xà phòng; S03-03 cân lệch về lọ rau mùi; S03-04 con rệp; S04-01 một trong năm người; S05-02 phân tử vỡ, thanh xà phòng ngắn lại. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | pop khung 0 (bọt), pop ở Khỉ thắc mắc và Khỉ ngạc nhiên, pop ở chi tiết con rệp; click nút theo dõi. DSN-A09 đạt. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Phẳng có khối bằng gradient trong scene_palette, nét tròn, chữ thật trên tấm nền xanh đậm, nhãn loạt 'Vị giác kỳ lạ #7', Khỉ 3 lần (thắc mắc, ngạc nhiên, đọc sách) + logo kết. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là từ khoá 2–5 từ ('vị đến từ mũi', 'mạnh gấp đôi kháng sinh', 'giã hoặc băm thật nhỏ'); khung 0 'rau mùi vị xà phòng?' nói trọn ý khi tắt tiếng. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi cảnh là SVG sinh bằng canh.py, chuyển động lớp bob/pulse/twinkle (bọt bay, chìa khoá trôi tới ổ, giọt nhỏ xuống, chày giã, dao băm). |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Hình tự vẽ; mặt người là hình hoạt hình đơn giản, không người thật; không logo hay thương hiệu xà phòng. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Mỗi đoạn là một khung mới (20 khung trong ~68 s), mỗi khung có lớp chuyển động; không khung tĩnh > 5 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Cùng hàm la() cho mọi lá rau mùi, cùng phan_tu() cho phân tử, cùng khoa() cho ổ khoá; hai không gian cố định: bếp cho đồ ăn, nền tối cho bên trong mũi và sơ đồ. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-03-a:tham-hoi, S03-01-a:ngac-nhien, S04-01-a:doc-sach) và có mặt ở cảnh kết S05-05-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
