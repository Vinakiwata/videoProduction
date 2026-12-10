# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** tom-tit-cu-dam
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-10T08:10:33+07:00 · **Chốt:** 2026-12-10T08:10:34+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `7cbd7c2ed97e15a6` |
| `00_brief/brief.yaml` | `fcafee274203d5dc` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 16 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 5 nguồn, 8 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 12 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 35.4s so với mục tiêu 40s (lệch 12%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: vỡ kính bể 1998, kính 1/4 inch ≈ 6 li (SRC3); dài cỡ bàn tay (SRC4: 15–30 cm); gia tốc như viên đạn súng trường (SRC4); chưa tới 3 phần nghìn giây (SRC3); 23 m/s ≈ 80 km/h (SRC2); lò xo yên ngựa (SRC1); bong bóng hơi và cú thứ hai, loé sáng (SRC1, SRC5, SRC3); vỡ vỏ ốc, cua (SRC5, SRC2). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 5 nguồn: bài gốc Nature 2004 (Patek và cộng sự), thông cáo Đại học California Berkeley, National Geographic, Viện Smithsonian, PBS Nature. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc: 'tăng tốc như viên đạn' (là gia tốc, không nói tốc độ bằng viên đạn); 'khoảng tám mươi cây số mỗi giờ'; 'một con tôm tít' năm 1998 (không nói mọi con đều làm được). |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân; không nêu tên người hay cơ quan trong lời đọc. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ, không thương hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật hay ảnh thật; tôm tít, con ốc vẽ hoạt hình; không cảnh máu me (vỏ ốc vỡ thành mảnh, không vẽ thịt). |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế; không khuyến khích nuôi hay trêu động vật nguy hiểm. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; hình tự vẽ; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề khẳng định đúng với nội dung, có sự việc 1998 được National Geographic ghi lại. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: cỡ bàn tay, tăng tốc như viên đạn, chưa tới 0,003 giây, lò xo yên ngựa, bong bóng hơi, cú thứ hai, vỡ vỏ ốc, vụ kính bể 1998, bình luận, tập sau, Theo dõi. Ước tính 35,4 s ở 4,58 âm tiết/giây (≤ 37 s); thêm nhịp thở ở timeline khoảng 39 s, trong khung 35–42 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc 2 giây: lời vào từ 0 s, câu đầu 9 âm tiết khẳng định lạ (không phủ định) trùng tiêu đề; câu 2 nâng lên: 'Nó chỉ dài cỡ bàn tay, mà cú đấm tăng tốc như viên đạn!'. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 4 cảnh: móc → cú đấm nhanh nhờ lò xo → móc giữa bài 'Nhưng vì sao mỗi cú đấm lại trúng con mồi hai lần?' ở khoảng 12,4 s (cộng nhịp thở khoảng 13,5 s) → bong bóng hơi, cú thứ hai, vỡ vỏ ốc, trả lời ở khoảng 15–23 s → vụ kính bể 1998 khép lại lời hứa tiêu đề → kết. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Hiện tượng 'cavitation' gọi bằng lời thường 'xé nước ra, tạo bong bóng hơi'; 'lò xo hình yên ngựa' có hình minh hoạ; tốc độ đổi ra 'cây số mỗi giờ' quen thuộc. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Giá trị: điều kỳ lạ có thật đo bằng camera tốc độ cao; một cơ chế dễ hiểu (lò xo); kết nối với lời hứa ở tập trước; lời mời bình luận dễ trả lời. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 9–22 âm tiết, xen câu hỏi ngắn ở giữa bài; kết ba câu ngắn với lời kêu gọi gắn tập sau. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại script.md: chính tả, dấu đúng ('tôm tít', 'yên ngựa', 'loé sáng'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Mỗi câu một ý; dài nhất S03-04 (22 âm tiết) có phẩy ngắt cụm. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Năm đọc bằng chữ ('một nghìn chín trăm chín mươi tám'); 'ba phần nghìn giây', 'tám mươi cây số mỗi giờ', 'sáu li' bằng chữ; không từ nước ngoài. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không thẻ cảm xúc; giọng thân thiện. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra, vd. S01-01 tay đấm chạm kính, vết nứt toả; S02-02 lò xo nén rồi bật; S03-01 bong bóng sinh ra trước tay đấm; S03-02 bong bóng vỡ, loé sáng. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: bể cá, tôm tít, bàn tay, vòng cung tốc độ, đồng hồ bấm giờ, lò xo yên ngựa, bong bóng, rạn san hô, ốc, sứa; Khỉ và logo. |
