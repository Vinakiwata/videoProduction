# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** meo-keu-meo-voi-nguoi-reels
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-29T15:56:50+07:00 · **Chốt:** 2026-12-29T15:56:51+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

22 mục: 22 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:50c785ef3452` |
| `01_script/script.yaml` | `a2dc6bb9964b6b0c` |
| `00_brief/brief.yaml` | `634b17f578e5ede7` |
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
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 3 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 20 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Đã xem storyboard.png (20 khung) và tờ ghép bằng hình thật (19 cảnh SVG đã vẽ, meo_khung.png ở 540 px): mỗi khung một focal là cảnh toàn khung. S01-01 hai mèo lớn ngồi trên bờ tường chiếm gần hết bề ngang; S01-03 mèo cam ngửa đầu kêu cạnh chân người; S02-02 mèo mẹ nằm đè mèo con trong giỏ; S03-02 bóng mèo mẹ mờ chồng lên người; S04-02 đồng hồ đo 'gấp'; S05-02 khuôn mặt người nheo mắt và mèo nheo mắt. Không khung nào có hơn 2 thứ tranh chú ý. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời và đúng nguồn: S01-01 hai mèo lớn miệng ngậm ('gần như không bao giờ kêu meo với nhau'); S01-02 mèo hoang ngồi lặng trên mái; S01-03 mèo nhà kêu với người, ba bong bóng meo; S02-01 mèo con ngửa đầu kêu 'mi!'; S02-02 mèo mẹ lỡ nằm đè con, quay lại ('khi bị mẹ lỡ nằm đè'); S02-03 hai mèo chạm mũi, đường mùi ('mùi, dáng đứng, cú chạm mũi'); S03-02 bóng mèo mẹ chồng lên người ('bạn giống như mèo mẹ'); S03-03 tiếng kêu → mũi tên → bát hạt ('kêu là được đáp'); S04-01 sóng gừ gừ đều có một vệt nhọn đỏ (tiếng khóc cao giấu trong tiếng gừ); S04-02 bốn người đeo tai nghe, kim đồng hồ ở vùng đỏ; S04-03 kéo cắt vệt nhọn, kim tụt về xanh ('lọc riêng tiếng khóc ra, bớt gấp'); S05-02 người nheo mắt, mèo nheo lại; S05-05 voi đứng im, nhấc một chân, vòng sóng mặt đất. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 3 SFX có lý do: pop khung 0 cùng hai mèo và chữ '0 tiếng meo', pop khi nhãn tập sau hiện, pop khi nút THEO DÕI hiện; ≤ 2 mỗi 10 s; không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Theo style kênh và luật kín khung: mọi khung tràn bốn mép (dây cờ hoặc kệ sách hoặc tủ bếp sát mép trên; sỏi, thước kẻ, gạch sàn hoặc cỏ sát mép dưới); chữ trên tấm nền xanh đậm; Khỉ 3 lần; màn kết có logo + nút. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là nhãn ngắn ≤ 5 từ: '0 tiếng meo', 'im lặng', 'meo! meo! meo!', 'học kêu meo từ đâu?', 'mèo con kêu suốt', 'gọi mẹ', 'mùi, dáng, chạm mũi', 'bạn là mèo mẹ', 'kêu là được đáp', 'gọi mẹ, giữ lại gọi bạn', 'tiếng khóc trong tiếng gừ', '50 người nghe thử', 'bỏ tiếng khóc: bớt gấp', 'mỗi nhà một kiểu meo', 'chớp mắt thật chậm', 'mèo chớp lại', 'Tập sau: voi nghe bằng gì?'; DSN-A07 đạt. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ thử bằng SVG: một hàm mèo chung (meo.py: ngồi, kêu, nằm khoanh, mèo con; 3 bộ lông) dùng ở 16 cảnh; bong bóng lời, giỏ mây, ống chân người, bát hạt, đồng hồ đo, sóng âm, kéo, nhà nhỏ, voi đều là hàm dùng chung; đã kiểm hình mèo ở 1080 px trước khi vẽ cảnh. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Không logo, không thương hiệu (hộp hạt ghi 'hạt', không tên hãng); mèo, người, voi vẽ chung không nhận dạng; Khỉ là linh vật kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Mỗi khung có chuyển động riêng: đuôi hai mèo vẫy so le và đầu nghiêng (S01-01), đuôi vẫy và đèn đường nhấp nháy (S01-02), ba bong bóng meo bật lần lượt (S01-03), dấu hỏi nảy và đầu nghiêng (S01-04), bong bóng 'mi!' (S02-01), mèo mẹ quay đầu (S02-02), đường mùi chạy (S02-03), cánh cửa lắc và đuôi (S03-01), bóng mèo mẹ hiện mờ (S03-02), mũi tên chạy và cánh tủ (S03-03), hai bong bóng (S03-04), vệt nhọn nhấp nháy và đầu mèo (S04-01), kim đồng hồ rung (S04-02), kéo cắt và kim tụt (S04-03), hai bong bóng nhún (S05-01), mí mắt khép (S05-02), đầu dụi và tim bay (S05-03, giữ 0,6 s), vòng sóng (S05-05). |
| DSN-C11 | Nhịp | Khung mở đầu cho thấy đúng vấn đề và chuyển động ngay từ khung 0 | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 (S01-01-a, ảnh bìa) là đúng vấn đề: hai mèo lớn ngồi đối mặt trên bờ tường, mỗi con cao khoảng 30% khung, cả cặp chiếm khoảng 90% bề ngang; đuôi vẫy ±16°, đầu nghiêng và camera tiến 8% ngay từ khung 0. Chữ móc '0 tiếng meo' 3 từ cỡ 100 px, y 12–20,2% (1/3 trên vùng an toàn), không lộ đáp án. Nhãn loạt 'Động vật kỳ lạ #24' chỉ hiện ở S01-04 (khoảng 8 s). 10 giây đầu đổi hình 4 lần: 0 s hai mèo, 3,3 s mèo hoang trên mái, 5,3 s mèo nhà kêu, 8 s dấu hỏi; không sơ đồ trừu tượng. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: con mèo nhà là cùng một mướp cam ở mọi khung có người (S01-03 → S05-03); mèo con cam ở giỏ là bản nhỏ của nó; bếp dùng chung một nền ở S01-03, S01-04, S03-02, S03-03; đồng hồ đo 'gấp' cùng hình ở S04-02 (đỏ) và S04-03 (xanh); S05-03 → S05-04 giữ khung. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-04-a:tham-hoi, S04-01-a:ngac-nhien, S05-03-a:vui-mung) và có mặt ở cảnh kết S05-06-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
