# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** mat-trong-guong
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-04T15:24:03+07:00 · **Chốt:** 2026-12-04T15:24:05+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:9243a59d3449` |
| `01_script/script.yaml` | `18fc33c76c921552` |
| `00_brief/brief.yaml` | `339f9b9bf6c263f9` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 12 đoạn kịch bản đều được phủ kín bởi 17 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 17 khung, 23 asset, mọi tham chiếu hợp lệ. Asset chưa dùng: A-KHOANH. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 24 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 24 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 4 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 17 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 18 SVG thật + 5 PNG linh vật (/tmp/sx_ghep_big.png) đủ 17 khung, mỗi khung một điểm nhìn chính: khung móc gương có bạn nhỏ + chữ 'người khác chưa từng thấy' 80 px + Khỉ thắc mắc; gương cạnh tấm ảnh 'bản lật!'; tấm ảnh 'vì sao ảnh trông lạ?'; người giơ tay trước gương; mặt cận có trục 'không ai đối xứng'; mặt lật có vòng khoanh 'đổi bên hết!'; gương có trái tim; hai ảnh 1977 (3 khung đổi lớp phủ) + Khỉ ngạc nhiên; bộ não; dãy mặt rồi vòng chọn bản đẹp + Khỉ thích lắm; tấm ảnh 'bạn không xấu đi!'; ba bạn; gương + ảnh + bình luận + Khỉ vui; màn kết. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: bạn nhỏ trong gương là bản lật của bạn nhỏ trong ảnh (cùng hàm kid() lật ngang cả khối: kẹp tóc, nốt ruồi, ngôi tóc ở hai phía ngược nhau — SRC2); người giơ tay phải nhìn từ sau, hình trong gương giơ tay cùng phía hình; hai ảnh thật/lật và hai dấu chọn (SRC1); dãy mặt chỉnh đẹp hơn/kém hơn, chọn bản đẹp hơn (SRC3). Không có hình điện thoại hay chi tiết đã bỏ khỏi lời. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 4 SFX, mỗi cái gắn một hành động: whoosh khung móc (S01-01, cùng lúc lời vào); pop Khỉ ngạc nhiên khi bạn bè chọn ảnh thật (S03-03); pop Khỉ vui (S05-01); click nút THEO DÕI (S05-02). DSN-A09 ≤ 5 mỗi 10 giây đạt. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn; dùng lại bộ hình đã duyệt của guong-va-anh (kid(), face_icon() cùng chi tiết lệch); sơ đồ ≤ 4 màu nhận diện trên nền xanh đậm; không bộ lọc nhoè; mọi chữ là phần tử chữ thật trên tấm nền; Khỉ PNG gốc phản ứng 3 lần (ngạc nhiên S03-03, thích lắm S04-02-b, vui S05-01) và thắc mắc ở khung móc (khung ảnh đại diện), logo ở màn kết. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá, nhãn, số: 'người khác chưa từng thấy', 'bản lật!', 'vì sao ảnh trông lạ?', 'giơ tay phải thử xem' + 'tay phải'/'tay trái?', 'không ai đối xứng', 'đổi bên hết!', 'não thích cái quen', '1977: một thí nghiệm', 'ảnh thật hay ảnh lật?', 'mình: ảnh lật / bạn bè: ảnh thật', 'não lén tô đẹp', '2008: thí nghiệm', 'nhận bản đẹp hơn là mặt mình', 'bạn không xấu đi!', 'người khác thấy thế', 'lật ảnh thử: gương hay ảnh?'. Không chép nguyên câu lời đọc; không ký hiệu ngoài font. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (18 SVG dùng lại từ canh.py/ve_hinh.py của guong-va-anh, chỉ vẽ những asset storyboard dùng + 5 PNG) và ghép đúng ô; vòng khoanh tính từ đúng tâm và tỉ lệ mặt cận; lớp phủ sơ đồ dùng chung viewBox 600×700; chuyển động là bob/twinkle/along có sẵn trong bộ dựng — và mọi sơ đồ có lớp nhún lớn (bài học render lại của guong-va-anh). |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: bạn nhỏ hoạt hình tự vẽ, không ảnh người thật hay người nổi tiếng; không dùng ảnh từ bài báo; nút THEO DÕI tự thiết kế; Khỉ là linh vật của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 49,1 s (4,5 âm tiết/giây), 17 khung, không khung nào quá 5 s: dài nhất S03-03-a 4,9 s (dấu chọn bật, Khỉ bật ở 35 %, hai ảnh nhún lệch nhịp), S05-01-a 4,3 s (bong bóng bật ở 30 %, Khỉ 50 %); ngắn nhất S01-02-a và S04-02-a 2,1 s. Khung móc: lời vào từ 0 s, cắt sang gương + ảnh ở giây thứ 2,5 — có thay đổi lớn trong 3 giây đầu. Các đoạn dài đã tách: S01-02, S02-02, S03-02, S04-02, S04-03. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một bạn nhỏ duy nhất xuyên suốt — luôn hình lật trong gương, chiều thật trong ảnh; gương mở bài, gương cạnh ảnh ở câu trả lời đầu và khép bài ở lời mời bình luận; cặp mặt cận → mặt lật (S02-02 a→b) cắt thẳng có chủ đích để thấy chi tiết nhảy bên; hai tấm ảnh giữ nguyên vị trí qua 3 khung (S03-02-a → S03-03, cắt chỉ đổi lớp phủ và chữ). |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S03-03-a:ngac-nhien, S04-02-b:thich-lam, S05-01-a:vui-mung) và có mặt ở cảnh kết S05-02-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Khung cuối S05-02-a/e5 có nhãn AI "Giọng đọc tạo bằng AI" 30 px, sát mép dưới (đáy 98.6% chiều cao), hiện khoảng 3.4 giây (ước; timeline kiểm lại bằng mốc thật). |
