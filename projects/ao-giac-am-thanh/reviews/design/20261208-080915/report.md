# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** ao-giac-am-thanh
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-08T08:09:15+07:00 · **Chốt:** 2026-12-08T08:09:17+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:a6eb8a878b5d` |
| `01_script/script.yaml` | `e971bb8159e80b4b` |
| `00_brief/brief.yaml` | `152ee762582b93ce` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 15 đoạn kịch bản đều được phủ kín bởi 17 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 17 khung, 15 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 28 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 28 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 8 tiếng động, dày nhất 4 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 17 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 11 SVG thật + 4 PNG linh vật (/tmp/sx_ghep.png) đủ 17 khung, mỗi khung một điểm nhìn chính: khung móc bạn nhỏ đeo tai nghe cầm điện thoại + chữ 'não bạn sẽ nghe ra câu không có thật'; cảnh gần hai tay giữ tai nghe; loa bật tiếng; dấu hỏi lớn + Khỉ thắc mắc; cột sóng âm 'lượt 1'; thẻ câu 80 px 'Hôm nay trời đẹp quá' (lượt 2), 'Hôm nay tôi mệt quá' (lượt 3); hai dải sóng y nguyên; bạn nhỏ bịt tai vòng sáng + Khỉ ngạc nhiên; 'câu thật' + dấu tích; sóng rõ → chỉ còn nhịp; não có ô trống được lấp; bong bóng 'trời đẹp hay tôi mệt?' + Khỉ vui; màn kết. Không khung rối; dấu hỏi dời khỏi mặt bạn nhỏ sau lần ghép đầu. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: ba lượt nghe là cùng một cột sóng nhảy (cùng đoạn âm); hai dải sóng giống hệt có dấu bằng (âm không đổi, SRC1/SRC3); sơ đồ sóng rõ → dải nhiễu chỉ còn đường bao 5 cụm âm tiết của 'Hôm nay trời đẹp quá' (SRC4, SRC5); não có ô trống được lấp bằng ô chữ (não đoán, SRC1/SRC3); thẻ câu hiện trước mỗi lượt nghe đúng thiết kế thí nghiệm (chữ trước tiếng, SRC2). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 8 SFX, mỗi cái gắn một hành động: whoosh khung móc (cùng lúc lời vào); pop Khỉ thắc mắc; 3 lần 'giọng nhiễu: S03-05' — đoạn âm thử nghiệm gắn với cột sóng nhảy trong ba đoạn im (không phụ đề); pop Khỉ ngạc nhiên; pop Khỉ vui; click nút THEO DÕI. DSN-A09 ≤ 5 mỗi 10 giây đạt. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn; bạn nhỏ dùng chung hàm figure()/head()/face() của kênh (chép từ giong-ghi-am) và hàm headphones() cho cả ba cảnh; sóng dùng chung env() (đường bao 5 âm tiết) cho sơ đồ hai dải và sơ đồ xoá chi tiết; brain() của kênh; sơ đồ ≤ 4 màu nhận diện trên nền xanh đậm; mọi chữ là phần tử chữ thật trên tấm nền. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá và câu thử nghiệm: 'não bạn sẽ nghe ra câu không có thật', 'bật tiếng lên!', '?', 'lượt 1/2/3', 'Hôm nay trời đẹp quá', 'Hôm nay tôi mệt quá', 'âm thanh y nguyên', 'não tự thêm vào', 'câu thật:', 'chỉ còn nhịp', 'não đoán, rồi lấp chỗ trống', 'lượt cuối, bạn nghe gì?', 'trời đẹp hay tôi mệt?', 'Cảm ơn bạn đã xem!'. Hai câu thử nghiệm là nội dung tương tác nên hiện đủ, 80 px. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (11 SVG bằng _src/canh.py và ve_hinh.py + 4 PNG) và ghép đúng ô; chuyển động: along gợn sóng âm từ điện thoại lên tai, bob (bạn nhỏ, nốt nhạc, cột sóng ba nhóm lệch nhịp, sơ đồ 10–40 px), twinkle (vòng loa, vòng sáng quanh đầu), along chấm đầu phát chạy dọc hai dải sóng. Mỗi sơ đồ có lớp chuyển động lớn. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: bạn nhỏ hoạt hình của kênh; tai nghe, điện thoại không logo hãng; đoạn âm tự tạo từ giọng đọc của video; nút THEO DÕI tự thiết kế; Khỉ là linh vật của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 35,9 s (4,58 âm tiết/giây đo trên giọng thật), 17 khung, không khung nào quá 5 s: dài nhất S04-02-a 3,8 s; 10 giây đầu đổi hình mỗi 1,1–1,6 s (móc a/b, loa, dấu hỏi, lượt 1, thẻ câu). Khung móc: lời vào từ 0 s, khung 0 đã có chuyển động (gợn sóng âm, bạn nhỏ nhún) và chữ móc. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một bạn nhỏ, một phòng ngủ xuyên suốt 10 giây đầu và mọi lượt nghe (cảnh rộng ↔ cảnh gần cắt cứng); cùng một cột sóng ở ba lượt nghe, cùng vị trí thẻ câu (thẻ lượt 2 và lượt 3 ở cùng chỗ để người xem thấy chỉ chữ đổi); sơ đồ giải thích mới chuyển sang nền xanh đậm sau giây 13; quay lại phòng ngủ ở lời mời bình luận. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-02-b:tham-hoi, S03-03-a:ngac-nhien, S05-01-a:vui-mung) và có mặt ở cảnh kết S05-02-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Khung cuối S05-02-a/e5 có nhãn AI "Giọng đọc tạo bằng AI" 30 px, sát mép dưới (đáy 98.6% chiều cao), hiện khoảng 3.3 giây (ước; timeline kiểm lại bằng mốc thật). |
