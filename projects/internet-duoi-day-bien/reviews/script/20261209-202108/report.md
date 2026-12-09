# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** internet-duoi-day-bien
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-09T20:21:08+07:00 · **Chốt:** 2026-12-09T20:21:10+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `a90bd80722946345` |
| `00_brief/brief.yaml` | `200cfba3a77628b6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 16 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 5 nguồn, 8 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 12 đoạn giọng, tốc độ 4.40–4.55 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 36s so với mục tiêu 40s (lệch 10%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: hơn 99% dữ liệu giữa các châu lục qua cáp biển (SRC1); cáp to cỡ ống nước tưới cây, sợi thuỷ tinh cỡ sợi tóc dẫn ánh sáng (SRC2, đọc trực tiếp trang FAQ); đầu 2023 cả 5 tuyến của Việt Nam gặp sự cố (SRC3, SRC4, SRC5); lưu lượng giảm 75% (SRC3); có tuyến mất mấy tháng mới sửa xong (SRC4). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 5 nguồn: TeleGeography (hãng nghiên cứu viễn thông theo dõi bản đồ cáp biển) ×2, Tuổi Trẻ, Báo Nhân Dân, Báo Trà Vinh dẫn báo cáo Bộ TT&TT. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc: 'hơn chín mươi chín phần trăm dữ liệu giữa các châu lục' (không nói 'mọi dữ liệu'); 'có lúc lưu lượng giảm tới ba phần tư'; 'có tuyến mất mấy tháng'. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân; không nêu tên nhà mạng hay công ty cáp; không vẽ bản đồ, không đường biên quốc gia (quyết định cố định của chủ dự án). |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ; không thương hiệu điện thoại hay ứng dụng nhắn tin. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật; bạn nhỏ, tàu, cáp là hoạt hình tự vẽ. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên kỹ thuật hay y tế. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; sự cố 2023 nêu đúng theo báo chí trong nước, không suy đoán nguyên nhân. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; hình tự vẽ; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề khẳng định đúng với nội dung (với tin nhắn ra nước ngoài, nói rõ ở câu 2 'gửi ảnh cho bạn ở Mỹ'). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: cáp đáy biển chở dữ liệu, 99%, cỡ ống nước, sợi thuỷ tinh dẫn ánh sáng, cáp đứt 2023, lưu lượng giảm, sửa lâu, bình luận, tập sau, Theo dõi. Ước tính 36,1 s ở 4,58 âm tiết/giây (≤ 37 s theo luật mới); thêm nhịp thở ở timeline khoảng 39,7 s, trong khung 35–42 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc 2 giây: lời vào từ 0 s, câu đầu 10 âm tiết khẳng định lạ (không phủ định) trùng tiêu đề; câu 2 nâng lên bằng ví dụ cụ thể 'Gửi ảnh cho bạn ở Mỹ? Nó lặn qua đáy biển Thái Bình Dương!'. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 4 cảnh: móc → sợi cáp (99%, cỡ ống nước, sợi thuỷ tinh) → móc giữa bài 'Vậy nếu sợi cáp bị đứt thì chuyện gì xảy ra?' ở khoảng 14,3 s (cộng nhịp thở khoảng 15,5 s) → sự cố Việt Nam 2023, trả lời ở khoảng 16–26 s → kết. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ 'cáp quang biển' minh hoạ bằng hình cáp và so với ống nước; 'sợi thuỷ tinh' so với tóc; 'lưu lượng' đi kèm 'mạng chậm hẳn'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Giá trị: hiểu một thứ dùng hằng ngày mà không thấy; liên hệ sự cố mạng chậm người Việt từng trải qua năm 2023; lời mời bình luận dễ trả lời. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 6–23 âm tiết, xen câu hỏi ngắn ở giữa bài; kết ba câu ngắn với lời kêu gọi mới gắn tập sau. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại script.md: chính tả, dấu đúng ('đại dương', 'thuỷ tinh', 'lưu lượng'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Mỗi câu một ý; dài nhất S03-01 (23 âm tiết) có phẩy ngắt cụm. Không ký hiệu trong lời đọc ('phần trăm', 'ba phần tư'). |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Năm đọc bằng chữ ('hai nghìn không trăm hai mươi ba'); số 'chín mươi chín phần trăm' bằng chữ; 'Mỹ', 'Thái Bình Dương' tiếng Việt, không từ nước ngoài. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không thẻ cảm xúc; giọng thân thiện. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra, vd. S01-01 cáp phát sáng dưới đáy, bạn nhỏ trên bờ; S02-02 ống nước cạnh khúc cáp cùng cỡ; S02-03 mặt cắt cáp, ánh sáng chạy trong lõi; S03-01 năm cáp lần lượt hiện dấu chéo. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: mặt cắt biển, cáp, điện thoại, vườn và ống nước, mặt cắt cáp, tàu sửa cáp, gấu nước; Khỉ và logo; không bản đồ. |
