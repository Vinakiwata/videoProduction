# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** ban-trung-sao-hoa
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-01T14:54:50+07:00 · **Chốt:** 2026-12-01T14:54:51+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `c7484a1859560bd0` |
| `00_brief/brief.yaml` | `21a9c1bea669e9bb` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 31 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 16 nguồn, 19 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 25 đoạn giọng, tốc độ 4.35–4.50 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 99.7s so với mục tiêu 110s (lệch 9%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 1 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: Sao Hỏa 24,08 km/s và Trái Đất 29,78 km/s, bán kính Trái Đất 6.378,1 km → 12.756 ÷ 24,08 ≈ 8,8 phút (NASA Mars Fact Sheet SRC1); hố Jezero rộng khoảng 45 km (JPL SRC13); tàu đã ở quỹ đạo quanh Mặt Trời ngay trên bệ phóng, tăng tốc ngắn rồi trôi (NASA Basics of Space Flight SRC2, Northwestern/JPL SRC3); chỉ cần thêm 2,945 km/s và lúc tới nơi Sao Hỏa nhanh hơn, vượt lên tàu (NASA Goddard SRC14); ngắm chỗ Sao Hỏa sẽ tới như chuyền bóng (JPL SRC4, Goddard SVS SRC9); quỹ đạo tốn ít năng lượng nhất và tàu tới đúng lúc Sao Hỏa tới (JPL SRC5); đường cong không thẳng, tín hiệu nửa đường 2 phút 22 giây (JPL SRC8); lực hút Mặt Trời uốn cong đường bay (ESA SRC16); 472 triệu km, 203 ngày (NASA SRC7); 45° và 26 tháng (Goddard SRC15, Planetary Society SRC6); ăng ten Deep Space Network (JPL SRC10); ba lần nắn đường (NASA NTRS SRC11); elip hạ cánh 7,7 × 6,6 km (JPL SRC12). Không khẳng định nào thiếu nguồn. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 16 nguồn, gần hết là NASA/JPL/Goddard (fact sheet, bài giảng Basics of Space Flight, báo cáo kỹ thuật NTRS, thông cáo, video giáo dục) và ESA, The Planetary Society; Northwestern (dựa trên JPL) chỉ để bổ trợ. Mỗi đoạn chứa khẳng định có source_ids. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc của nguồn: 'chưa đầy chín phút' (8,8 phút), 'gần ba mươi' (29,78), 'chừng ba ki lô mét mỗi giây' (2,945), 'gần bảy tháng' (203 ngày), 'chừng bốn mươi lăm độ', 'chừng tám ki lô mét' (7,7 × 6,6 km, nói rõ là 'vùng hạ cánh dự kiến'), 'gần như tắt máy' (vẫn có ba lần nắn đường), 'hơn hai phút' (2 phút 22 giây). 'Tên lửa' theo tiêu đề nhưng lời đọc nói rõ tên lửa rồi tàu. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. 'Bắn trúng' chỉ là ẩn dụ đưa tàu khoa học tới đúng đích. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức: NASA, tàu Perseverance, các mốc 2020–2021 đúng theo nguồn; không nêu tên cá nhân trong lời đọc. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ (is_advertising false); tên NASA và tàu Perseverance là dẫn chứng khoa học, không sản phẩm hay thương hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không nêu tên hay hình ảnh cá nhân đương thời; các bạn nhỏ trên xe khách và sân bóng là hình minh hoạ chung. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không nội dung y tế, pháp lý, tài chính. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực (từ 'bắn' chỉ là phép so sánh với tiêu đề, hình là tên lửa khoa học và tàu tự hành), không thù ghét, không tin giả; phù hợp mọi lứa tuổi. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết, diễn đạt lại thông tin; hình sẽ tự vẽ (quỹ đạo, Sao Hỏa, Trái Đất, tên lửa, xe khách, sân bóng, ăng ten, bề mặt Sao Hỏa); không dùng ảnh NASA; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Hành tinh chạy 24 km/giây, sao tên lửa vẫn bắn trúng?' được trả đủ bằng ba bí mật (cùng chạy, ngắm trước, nắn đường) và con số thật của Perseverance; có thêm bất ngờ cuối: chính Sao Hỏa đuổi kịp tàu. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ ba bí mật của mục tiêu với ví dụ xe khách, chuyền bóng; Trái Đất gần 30 km/s; chỉ thêm chừng 3 km/s; ngắm chỗ sẽ tới, nửa elip, 45°, 26 tháng; ăng ten, ba lần nắn đường, vùng hạ cánh chừng 8 km sau 472 triệu km; gỡ hiểu lầm bay thẳng; câu hỏi bình luận và CTA đúng brief.cta. Ước tính 99,7 s (25 đoạn giọng ở 4,50 âm tiết/giây — hiệu chỉnh từ giọng thật của chính video này + 1 s ảnh bìa) trong ±15% của 110 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: ảnh bìa '24 KM/GIÂY — VẪN BẮN TRÚNG?' + whoosh; câu đầu đưa con số gây choáng ('Sao Hỏa lao quanh Mặt Trời hai mươi bốn ki lô mét mỗi giây.'), câu hai cụ thể hoá ('chưa đầy chín phút… băng qua bề rộng Trái Đất'), câu ba đặt câu hỏi của tiêu đề ('Làm sao bắn trúng?'). |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 5 cảnh: móc → bí mật 1 (cùng chạy) → bí mật 2 (ngắm trước) → bí mật 3 (nắn đường) → kết. Cấu trúc đánh số 'Bí mật thứ nhất/hai/ba' giúp người xem theo dõi; cầu nối 'Giống như', 'Nên', 'Như', 'Nhiều người nghĩ… Thật ra', 'Vì', 'Kết quả', 'Và bất ngờ nhất', 'Vậy bí quyết là'. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ khó: không dùng 'quỹ đạo chuyển Hohmann', 'delta-v', 'cận nhật', 'Deep Space Network' trong lời đọc — nói 'nửa vòng elip quanh Mặt Trời, con đường tốn ít nhiên liệu nhất', 'nhanh hơn chừng ba ki lô mét mỗi giây', 'ăng ten khổng lồ'; 'cửa sổ phóng' giải thích ngay bằng 'phải gặp nhau đúng chỗ, đúng lúc'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt bằng câu tóm ba bí mật 'cùng chạy, ngắm trước, và nắn đường', có bất ngờ cuối (Sao Hỏa đuổi kịp tàu), gỡ hiểu lầm bay thẳng, con số thật gây ấn tượng (472 triệu km mà vùng hạ cánh chừng 8 km), câu hỏi bình luận mở. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Ảnh bìa im lặng 1 s. Câu ngắn tạo nhịp: 'Bí mật thứ nhất: chính chúng ta cũng đang chạy.', 'Bí mật thứ ba: bắn rồi vẫn còn sửa được.'; câu hỏi tạo ngừng 'Làm sao bắn trúng?'; đối lập 'Nhiều người nghĩ tàu bay thẳng. Thật ra…'. Timeline thêm nhịp thở. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ script.md: chính tả, dấu đúng ('ki lô mét', 'bệ phóng', 'xe khách', 'khoảng trống', 'elip', 'cửa sổ phóng', 'ăng ten', 'nắn lại'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; từ nói hằng ngày ('lao', 'đẩy thêm', 'thả trôi', 'chuyền bóng', 'nắn đường', 'đuổi kịp'). Câu dài nhất khoảng 26 âm tiết (S03-04) có dấu chấm và phẩy ngắt. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Mọi số viết bằng chữ ('hai mươi bốn', 'chín phút', 'bốn mươi lăm', 'ba mươi', 'ba ki lô mét', 'bảy tháng', 'bốn trăm bảy mươi hai triệu', 'hai trăm lẻ ba ngày', 'bốn mươi lăm độ', 'hai mươi sáu tháng', 'hai phút', 'ba lần', 'nửa tỉ', 'tám ki lô mét'). Tên nước ngoài duy nhất 'Perseverance' khai meta.pronunciation 'Pơ xơ vi rần' (viết rời, đúng vần); phụ đề vẫn hiện đúng tên tàu. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc; giọng thân thiện, nghiêm túc vừa phải; nhấn bằng đánh số bí mật, câu hỏi và cú lật cuối. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng chính + chuyển động + điều cần nhận ra, vd. S01-02 Sao Hỏa lướt ngang qua hình Trái Đất (nhanh khủng khiếp); S02-03 tên lửa trên bệ phóng mà Trái Đất đang chạy (đã chạy sẵn); S02-04 hai bạn ném bóng trong xe khách, cây ngoài cửa lùi nhanh (cùng chạy thì dễ); S03-02 bóng mờ Sao Hỏa ở chỗ tương lai, đường ngắm nét đứt (ngắm trước); S03-04 đường thẳng bị gạch, nửa elip vẽ dần (không bay thẳng); S04-04 ba chớp lửa nắn đường; S04-06 Sao Hỏa từ phía sau đuổi tới tàu (cú lật). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: hệ Mặt Trời nhìn từ trên với quỹ đạo, hành tinh, tàu; tên lửa và bệ phóng; xe khách và sân bóng có bạn nhỏ hoạt hình; ăng ten chảo; bề mặt Sao Hỏa có hố và tàu tự hành giản lược; Khỉ và logo dùng PNG của kênh. Không ảnh thật, không logo NASA. |
