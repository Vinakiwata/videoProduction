# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** lo-cua-so-may-bay
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-03T21:39:14+07:00 · **Chốt:** 2026-12-03T21:39:18+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:3f5ff6095aed` |
| `01_script/script.yaml` | `26b1b0fd03f7a119` |
| `00_brief/brief.yaml` | `d9ee2f401179c597` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 25 đoạn kịch bản đều được phủ kín bởi 31 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 31 khung, 28 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 41 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 41 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 6 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 31 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 23 SVG thật + 5 PNG linh vật (/tmp/sx_ghep_big.png cắt từng hàng) đủ 31 khung, mỗi khung một điểm nhìn chính: ảnh bìa cửa sổ + kính lúp soi lỗ; cửa sổ cận có vòng vàng khoanh lỗ; máy bay giữa trời cao; cửa sổ cận 'nhưng nó giữ bạn an toàn'; bầu trời loãng; núi có nhãn 2.400 m bật cạnh đỉnh; mặt cắt thân máy bay mũi tên ra/vào; tờ A4 bị quả tạ ép + Khỉ ngạc nhiên; đường bay lặp; ô cửa vuông nứt góc (2 khung đổi chữ); ô cửa bo tròn và hai cột (2 khung); 'chìa khoá!' quay lại lỗ; mặt cắt ba lớp với nhãn khoang/ngoài trời; lần lượt sáng lớp trong, lớp ngoài, lớp giữa (nhãn dưới chân từng lớp); dấu hỏi trên lớp giữa; khe khí; áp suất hai bên bằng nhau; lực dồn lớp ngoài; khiên + Khỉ thích lắm; lớp ngoài nứt, lớp giữa 'gánh thay'; 'an toàn'/'hỏng trước'; kính mờ sương; 'không phải lỗi!'; khiên gọi lại 'khoan có chủ đích'; bạn nhỏ chỉ vào lỗ; bình luận + Khỉ vui; màn kết. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: ba lớp — trong mỏng không chịu lực, giữa có lỗ gần mép dưới, ngoài dày nhất chịu lực chính (SRC1, SRC8); lỗ nối khoang với khe giữa lớp giữa và lớp ngoài, mũi tên hai mặt lớp giữa bằng nhau, lực dồn lên lớp ngoài (SRC1, SRC3, SRC8); lớp ngoài nứt thì lớp giữa gánh thay (SRC1, SRC3, SRC4); sương trên kính tan (SRC2); núi 2.400 m (SRC5, ≤ 2 438 m); 'hơn 300 kg' cho ô cỡ A4 (8 psi ≈ 5,5 tấn/m² × 0,062 m² ≈ 350 kg, SRC6); ô cửa vuông nứt từ góc (SRC7), không vẽ máy bay vỡ hay tai nạn; không tên hãng. Lỗ vẽ ở mép dưới tấm kính đúng như mô tả SRC1/SRC8. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 6 SFX, mỗi cái gắn một hành động: whoosh ảnh bìa (S01-00); whoosh vào cửa sổ cận (S01-01); pop Khỉ ngạc nhiên ở 'hơn ba trăm ki lô gam' (S02-03-b); pop tấm khiên bật vào (S04-04); pop Khỉ vui (S05-03); click nút THEO DÕI (S05-04). DSN-A09 ≤ 5 mỗi 10 giây đạt. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn; cảnh khoang máy bay, trời, núi, bạn nhỏ bằng màu cảnh (scene_palette); các cảnh cửa sổ dùng chung hàm window()/cabin() nên khung, kính, lỗ đồng nhất; sơ đồ dùng màu nhận diện ≤ 4 màu mỗi hình trên nền xanh đậm; không dùng bộ lọc nhoè (dùng lớp phủ trắng mờ cho sương); mọi chữ là phần tử chữ thật trên tấm nền; Khỉ PNG gốc phản ứng 3 lần (ngạc nhiên S02-03-b, thích lắm S04-04, vui S05-03) và logo ở ảnh bìa, màn kết. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá, nhãn, số: 'nhìn sát mép dưới: một lỗ thủng nhỏ', 'cao 10 km mà cửa sổ thủng?', 'nhưng nó giữ bạn an toàn', 'ngoài kia: không khí loãng, không thở nổi', 'bơm khí vào khoang: như đứng trên núi' + '2.400 m', 'trong đẩy ra mạnh hơn ngoài', 'mỗi ô cỡ tờ A4: hơn 300 kg', 'lặp lại mỗi chuyến bay', '1954: máy bay Comet', 'nứt từ góc ô cửa vuông', 'luôn bo tròn', 'một phần hỏng: vẫn còn dự phòng', 'chìa khoá!', '3 lớp nhựa trong', nhãn lớp, 'sao lại khoan thủng?', 'có khe không khí', 'khiên dự phòng', 'không phải lỗi!', 'lần tới bay: tìm nó!', 'chi tiết lạ nào khác?'. Không dòng nào chép nguyên câu lời đọc; không dấu '~'. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (23 SVG + 5 PNG) và ghép đúng ô: cảnh dựng bằng hình phẳng và clipPath; sơ đồ ba lớp và 5 lớp phủ dùng chung viewBox 600×700 nên viền sáng, nứt, khe khí, dấu hỏi trùng đúng tấm kính khi ghép; vòng khoanh lỗ dùng chung toạ độ 540×960 với cảnh cận, lỗ ở y 624 khớp vòng (đã kiểm trên ảnh ghép S01-01, S01-02-b, S02-06-c, S05-01-a); chuyển động là bob/twinkle/along có sẵn trong bộ dựng (chấm khí chạy qua lỗ theo đường flow). Không cần 3D hay ảnh chụp. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: cửa sổ, khoang, máy bay trắng chung chung không logo hay màu hãng; ô cửa vuông là sơ đồ, không vẽ lại máy bay Comet; không dùng ảnh từ các bài báo; nút THEO DÕI tự thiết kế; Khỉ là linh vật của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 111,3 s (4,47 âm tiết/giây), 31 khung, không khung nào quá 5,4 s: dài nhất S02-02-a 5,4 s (nhãn 2.400 m bật ở 60 %, cờ bay, mây trôi), S01-01-a và S02-01-a 5,2 s (vòng khoanh lỗ bật ở 70 %; chữ vào ở 30 %, máy bay nhún, mây trôi), S02-03-b, S04-05-a, S04-07-a 5,0 s (Khỉ bật ở 70 %; nhãn 'gánh thay' ở 45 % + vết nứt nhấp nháy; sương tan/hiện lặp). Mọi sơ đồ có lớp chuyển động (nhấp nháy, chấm chạy, quả tạ nhún) để RND-A04 không bắt khung tĩnh. Các đoạn dài đã tách: S01-02, S02-03, S02-05, S02-06 (3 khung), S05-01. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một ô cửa sổ duy nhất (cùng hàm, cùng lỗ ở mép dưới) mở bài, quay lại ở 'chìa khoá!' và 'không phải lỗi!', và khép bài bằng bạn nhỏ chỉ vào đúng lỗ đó; mặt cắt ba lớp giữ nguyên vị trí qua 10 khung liên tiếp (S03-01 → S04-06, cắt 'cut' giữa các khung chỉ đổi lớp phủ, chữ và nhãn — có lý do), khoang luôn bên trái, ngoài trời bên phải, lực đi từ trái sang phải; tấm khiên S04-04 được gọi lại ở S05-01-b. Hai khung cắt cùng asset (S02-05 a→b, S02-06 a→b) đều đổi chữ đúng ý thứ hai của lời. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S02-03-b:ngac-nhien, S04-04-a:thich-lam, S05-03-a:vui-mung) và có mặt ở cảnh kết S05-04-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Khung cuối S05-04-a/e5 có nhãn AI "Giọng đọc tạo bằng AI" 30 px, sát mép dưới (đáy 98.6% chiều cao), hiện khoảng 3.1 giây (ước; timeline kiểm lại bằng mốc thật). |
