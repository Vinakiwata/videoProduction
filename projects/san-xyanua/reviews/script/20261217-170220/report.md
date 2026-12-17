# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** san-xyanua
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-17T17:02:20+07:00 · **Chốt:** 2026-12-17T17:02:22+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 30 đạt, 0 trượt, 0 lỗi kiểm tra, 2 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `6fbcf2ade03aa6a6` |
| `00_brief/brief.yaml` | `9fd66058657dc6c8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 27 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 6 nguồn, 18 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 20 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 61.8s so với mục tiêu 70s (lệch 12%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 2 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng câu với nguồn: sắn chứa linamarin phân giải thành hydrogen cyanide khi tế bào vỡ, gọt và thái làm vỡ tế bào, nấu chín loại bỏ được (SRC1); giã làm vỡ ngăn tế bào cho linamarin gặp men linamarase (SRC2); men nằm ở thành tế bào, acetone cyanohydrin tự phân rã thành HCN trên 30 °C (SRC3); lá sắn nhiều chất sinh xyanua gấp khoảng 10 lần củ (SRC2); bỏ vỏ, hai đầu, ngâm cho chất độc tan, luộc mở nắp cho hơi thoát, không ăn sắn đắng (SRC4); sắn càng đắng càng nhiều độc, ngộ độc nặng do ăn sống, chưa chín, cả vỏ (SRC5); bỏ xơ, ngộ độc nặng không cấp cứu kịp có thể tử vong (SRC6). Đã sửa 'ngăn giữa' thành 'một ngăn', vì nguồn chỉ nói chất và men nằm ở hai ngăn khác nhau, men ở thành tế bào. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 18/20 đoạn giọng có source_ids; chỉ đoạn giới thiệu tập sau và lời mời theo dõi không có khẳng định cần nguồn. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Không phóng đại: nói 'chất sinh ra xyanua', không nói củ sắn 'chứa xyanua'; lời khuyên y tế chỉ là 'đến cơ sở y tế ngay', không hướng dẫn tự chữa, không nêu liều lượng. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung an toàn thực phẩm, có lời khuyên đến cơ sở y tế; không hướng dẫn gây hại. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên cá nhân hay tổ chức. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ➖ Không áp dụng | Không quảng cáo hay tài trợ. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có người thật hay dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Có lời khuyên sức khoẻ ở mức phòng ngừa phổ thông, lấy từ cơ quan an toàn thực phẩm và bệnh viện; khuyên đến cơ sở y tế khi có dấu hiệu, không thay chẩn đoán. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực; cảnh chuột cắn sắn chỉ minh hoạ khí xyanua. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết, hình tự vẽ; nguồn chỉ dùng ý và số liệu. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề đúng nội dung và có nguồn; video nói rõ sơ chế đúng thì ăn an toàn, không gây hoảng sợ. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief: cơ chế mìn hai ngăn, ba bước có lý do, lá sắn và sắn đắng, CTA theo dõi; giữ đúng lời hứa cuối tập sầu riêng. Gọi cả hai tên sắn và củ mì ngay câu đầu để người xem cả nước nhận ra. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc 4 bước: 0 s đảo ngược 'Củ sắn, hay củ mì, bạn luộc hôm qua có chứa chất sinh ra xyanua' (gọi cả tên miền Bắc và miền Nam theo góp ý chủ dự án 17/12; chữ khung 0 'sắn, củ mì sinh ra xyanua' đọc được khi tắt tiếng); ~3,3 s bằng chứng say sắn; ~7 s câu hỏi mâu thuẫn; ~10 s lời hứa 'ba bước tháo ngòi'; trả lời từ ~13 s. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Một mạch nhân quả: hai ngăn tách riêng → nguyên vẹn vô hại → vỡ tế bào thì sinh khí → mỗi bước sơ chế đánh vào một khâu (bỏ nơi nhiều độc, chất tan vào nước, khí bay hơi) → lá và sắn đắng nhiều độc hơn → lời khuyên y tế. Nối với tập tỏi ('mìn hai ngăn'). |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ giải nghĩa ngay: linamarin là 'chất trong ngăn', men là 'kíp nổ'; xyanua gọi là 'khí'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Khép bằng mẹo kèm lý do (luộc mở vung và nói với cả nhà vì sao), ngắt 1 giây, giới thiệu tập sau rau mùi, lời mời theo dõi. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Ngắt 1 giây trước giới thiệu tập sau; câu móc giữa video ở 39,4 s (lá sắn gấp 10 lần); câu ngắn xen câu dài. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại 20 đoạn: đúng chính tả và dấu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu nói hằng ngày, 9–20 âm tiết, chủ ngữ và động từ đứng đầu. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Khai phát âm 'xyanua' → 'xi a nua', 'linamarin' → 'li na ma rin'; chữ giữ đúng chính tả. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có vật chính, chuyển động, điều cần nhận ra; cách dẫn hình mới: tế bào sắn như chiếc két hai ngăn. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng SVG: củ sắn, tế bào két hai ngăn, hạt men, khí, nồi luộc, chậu ngâm, lá sắn, rau mùi. |
