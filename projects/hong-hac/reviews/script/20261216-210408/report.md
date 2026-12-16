# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** hong-hac
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-16T21:04:08+07:00 · **Chốt:** 2026-12-16T21:04:10+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `3b570b7f7c5df69a` |
| `00_brief/brief.yaml` | `3eda36ba9a7b2f93` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 31 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 10 nguồn, 19 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 24 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 85.5s so với mục tiêu 85s (lệch 1%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 2 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định: sữa đỏ tươi nhờ cùng sắc tố làm lông hồng, khách tưởng chim con chảy máu, mỏ con nhỏ thẳng chưa lọc thức ăn (SRC1); con nở lông xám trắng, carotenoid làm cà rốt màu cam, có trong tảo mà tôm ăn, hồng hạc ăn tảo và tôm (SRC2); cả bố mẹ mớm sữa đỏ, cuối mùa gần như trắng (SRC3, SRC7); động vật không tự tạo carotenoid, ăn tốt trước khi thay lông thì lông đậm, cọ má vào tuyến rồi xoa lên cổ, ngực, lưng (SRC4); dầu tuyến đuôi chứa đúng sắc tố của lông, bôi làm lông đậm, nhóm Amat ở Tây Ban Nha (SRC5); ngừng cọ vài ngày màu phai dưới nắng (SRC6); vườn thú cho ăn sắc tố để giữ màu (SRC7); con hồng dần trong 2–3 năm (SRC8); ăn nhiều beta-carotene vài tuần làm lòng bàn tay ngả vàng cam, vô hại, tạm thời, không vàng lòng trắng mắt (SRC9, SRC10). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định gắn source_ids SRC1–SRC10; câu hỏi, câu móc giữa video, câu kết, teaser, CTA, đoạn lặng không có khẳng định mới cần nguồn. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | 'Tấm gương', 'trang điểm', 'chảy sang con' là hình ảnh so sánh có cơ sở nguồn; 'đổi màu thật' giới hạn đúng ở lòng bàn tay ngả vàng cam khi ăn rất nhiều trong vài tuần, có nói vô hại; không khuyên ăn uống, không chẩn đoán. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung khoa học thực phẩm, không có nội dung cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên người hay hãng; nhóm nghiên cứu nói là 'các nhà khoa học Tây Ban Nha' kèm điều họ đo được. Nội dung sức khoẻ trung tính, nói rõ vô hại. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo/tài trợ; 'sữa' nói chung, không nhãn hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Mẹo uống sữa khi ăn quá cay là mẹo ăn uống thông thường có nguồn thử nghiệm (SRC5), không phải lời khuyên y tế; không nói về bệnh. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không có hình ảnh gây sợ; chuột và chim vẽ thân thiện. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ phẳng, không dùng ảnh thật của vườn thú. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Hồng hạc nuôi con bằng sữa đỏ' đúng nguồn SRC1, SRC3. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ màu từ thức ăn, sữa đỏ, trang điểm, cà rốt ở người; CTA theo dõi. Ước tính 85,5 s / mục tiêu 85 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Mở đầu 4 bước và bài học giữ chân: khung 0 đang chuyển động (bố mẹ mớm sữa đỏ); câu đầu chắc chắn, đảo ngược; bằng chứng lạ (khách tưởng chảy máu, con xám, bố mẹ phai) 2,9 s; câu hỏi có mâu thuẫn 9,8 s; lời hứa chạm người xem (cà rốt nhà bạn) 13,3 s; không trả lời câu móc trong mở đầu; câu trả lời đầu tiên 15,7 s; không có đoạn đoán sai. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Chuỗi nhân quả, mỗi góc trả lời câu hỏi góc trước: màu từ đâu? → không tự làm, carotenoid từ tảo qua tôm vào lông (chứng cứ: vườn thú phải trộn sắc tố) → màu là tấm gương bữa ăn → còn chim con? mỏ chưa lọc được → sữa đỏ chở sắc tố, bố mẹ phai, con 2–3 năm mới hồng → câu hỏi giữa video 47,6 s 'biết trang điểm' → tuyến dầu, cọ lên lông (chứng cứ: Tây Ban Nha đo) → lời hứa cà rốt ở người → câu kết khép vòng sữa đỏ. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Mỗi tầng có ví dụ đời thường (cà rốt, tấm gương, trang điểm) + cơ chế (chuỗi tảo, tôm, lông; sữa chở sắc tố; dầu chứa sắc tố) + chứng cứ + hệ quả; carotenoid đọc 'ca rô tê nô ít' một lần, giải thích ngay bằng cà rốt. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S06-01 khép câu mở (sữa đỏ trao màu); lặng 1 s S06-02; teaser tập #16 bọ Namib theo loat_san_xuat; CTA. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 10–20 âm tiết, không cắt vụn; nhịp ở chỗ đổi ý ('Còn chim con?', 'Nhưng chuyện lạ nhất là', 'Còn củ cà rốt?'). |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đã đọc lại toàn bộ: chính tả, dấu đúng. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Văn nói: 'Còn chim con?', 'Có thật đấy' đã gọn thành 'đổi màu thật'. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số viết chữ (hai, ba năm); carotenoid 'ca rô tê nô ít'. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra (mớm sữa đỏ, chim con lấm đỏ, bố mẹ phai, mũi tên màu, cà rốt, lọc nước, chuỗi tảo tôm lông, máng sắc tố, hai chim đậm nhạt, hai mỏ, mặt cắt cổ, sắc tố chảy sang con, thanh thời gian, soi nước, tuyến dầu, cọ lông, thước đo màu và mặt trời, bàn tay, mắt, bọ Namib). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Vẽ được bằng SVG phẳng: module hồng hạc mới (bố mẹ hồng/nhạt, chim con xám), tảo, tôm, cà rốt, bàn tay, mắt; dùng lại công thức cảnh hồ của kênh. |
