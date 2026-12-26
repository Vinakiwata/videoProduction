# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** luot-shorts
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-26T23:32:16+07:00 · **Chốt:** 2026-12-26T23:32:17+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:c227996cbe2e` |
| `01_script/script.yaml` | `1ac250f221043b78` |
| `00_brief/brief.yaml` | `b1477c5252ba94cf` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 16 đoạn kịch bản đều được phủ kín bởi 18 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 18 khung, 24 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 23 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 23 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 4 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 18 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Đã xem storyboard.png (18 khung) và bản vẽ thật các cảnh mới cỡ 540 px: mỗi khung một focal là cảnh toàn khung. S01-01 (ảnh bìa) là bàn tay lướt điện thoại dưới đồng hồ treo tường có kim phút quay nhanh, nhãn '1 video = 1 tiếng?' và 'Đời thường kỳ lạ #4' hiện từ khung 0, Khỉ thắc mắc góc phải dưới chỉ chạm mép tay. Hai hộp A/B xếp trên–dưới đúng luật bố cục dọc (so sánh trên–dưới), chữ A, B lớn đọc được ở cỡ điện thoại. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời: S01-02 hai hộp A, B đúng 'hai con chim bồ câu'; S02-01 chim mổ nút, hạt rơi; S02-02 hộp A mười chấm sáng đủ, máng đầy, chim nằm nghỉ thở đúng 'mổ mười lần là chắc chắn có hạt… nghỉ'; S02-03 hộp B có dấu hỏi, hạt trong máng lúc hiện lúc mất, chim mổ nhanh; S02-04 hai máng trống, A nằm nghỉ, B vẫn mổ; S03-01 khung tròn chim B mổ cùng nhịp ngón cái vuốt ('mỗi lần vuốt là một lần mổ'); S03-02 video chán/hay rồi cột video có một ngôi sao; S03-03 não im với bát cơm rồi loé sáng; S03-04 sách có trang cuối cạnh bảng tin không đáy; S04-01 hộp A mờ, hộp B viền vàng có chiếc điện thoại ('bạn = chim B'); S04-02 thẻ nhắc hồng tâm + đồng hồ cát, ngón cái bấm nút vàng; S04-03 hai thanh chạy ra: không nhắc dài, có lời nhắc ngắn. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 4 SFX có lý do: whoosh nhẹ khung 0; click khi chim mổ nút (S02-01); pop khi nhãn tập sau hiện; pop khi nút THEO DÕI hiện. Mật độ ≤ 2 mỗi 10 s. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Theo style kênh và luật kín khung: mọi khung là cảnh tràn bốn mép (phòng ngủ tối, phòng thí nghiệm cũ, góc lớp học, bàn học, góc học tập); hai thanh so sánh đặt trên bảng tối có khung gỗ trong phòng ngủ, không trên nền phẳng. Thanh dùng màu nhận diện (trắng, xanh lá #669F2D, DSN-A06 đạt). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là nhãn ngắn ≤ 5 từ, không chép cả câu: '1 video = 1 tiếng?', 'vì sao không dừng được?', 'mổ nút, có hạt', 'chim A: chắc chắn có hạt', 'chim B: lúc có lúc không', 'hết hạt: B vẫn mổ', 'vuốt = mổ nút', 'chán = không hạt', 'video hay ở đâu?', 'thích điều bất ngờ', 'dopamine bùng lên', 'không có trang cuối', 'bạn = chim B', 'tự đặt điểm dừng', 'lướt ít hơn' + hai nhãn thanh; không dùng ký tự ngoài font (bỏ '→'). DSN-A07 đạt thời gian đọc. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Asset vẽ được bằng SVG và đã vẽ thử: đồng hồ treo tường, hai hộp mặt cắt thu nhỏ có chữ A/B, chấm đếm, dấu hỏi, khung tròn chim, thẻ nhắc hồng tâm + đồng hồ cát + nút, bảng tối; tái dùng mặt cắt hộp, não, sách–bảng tin, màn gõ chữ, màn kết. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Không logo nền tảng, không thương hiệu; người xem chỉ là bàn tay không nhận dạng; Khỉ là linh vật kênh; bỏ hẳn máy đánh bạc. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Khung dài nhất S03-04 (4,9 s) có bảng tin trôi liên tục và mũi tên nhấp nháy; S04-03 (5,5 s) có hai thanh chạy ra lần lượt và sao, trăng chuyển động; các khung ≥ 4 s khác có chim mổ/nghỉ, cột video trôi. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: hai hộp A/B cùng bố cục ở S01-02, S02-04, S04-01 (khép vòng 'bạn = chim B'); cận hộp A, B dùng cùng mặt cắt với S02-01; phòng ngủ tối giữ cho mọi khung điện thoại; chim B trong khung tròn S03-01 nối phòng thí nghiệm với điện thoại. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-01-a:tham-hoi, S04-01-a:ngac-nhien, S04-02-a:vui-mung) và có mặt ở cảnh kết S05-04-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
