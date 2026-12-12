# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** ca-map-greenland
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-12T22:25:44+07:00 · **Chốt:** 2026-12-12T22:25:45+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `f3d13f47d5d94d1d` |
| `00_brief/brief.yaml` | `15afec2988a83114` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 22 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 5 nguồn, 15 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 17 đoạn giọng, tốc độ 4.40–4.58 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 73.4s so với mục tiêu 65s (lệch 13%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 2 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng số với SRC1/SRC3: ít nhất 272 năm, 392±120 (con 502 cm) → 'có thể gần 400'; trưởng thành 156±22 → 'khoảng 150'; dài thêm <½ inch/năm → 'khoảng 1 cm'; 28 con, 3 con nhỏ nhất có cacbon thử bom → sinh sau ~1960; đốt sống không vôi hoá. Năm sinh ~1500–1740 < Quang Trung 1753 (SRC5, Báo Nghệ An: Nguyễn Huệ 1753) nên câu móc giữ 'có thể'. Không khẳng định con được đo còn sống: chỉ 'đồng loại có thể vẫn đang bơi'. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định đều gắn source_ids SRC1–SRC5; teaser và CTA không có khẳng định cần nguồn trong tập này. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Không nói cacbon 'cũ dần như đồng hồ'; cơ chế đúng theo nghiên cứu: lõi giữ cacbon nước biển năm tạo ra, dấu thử bom làm mốc, kết hợp tốc độ lớn để tính ngược tuổi con lớn. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung sinh học biển, không có nội dung cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Nhắc vua Quang Trung chỉ làm mốc năm sinh 1753 (SRC5, Báo Nghệ An), không gán lời hay hành động. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo/tài trợ. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có cá nhân hay dữ liệu riêng. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không có nội dung y tế/pháp lý/tài chính. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Thử bom chỉ nhắc như mốc lịch sử khoa học, hình là biểu đồ đường cacbon, không vẽ vụ nổ hay bạo lực. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ (cá mập đã duyệt 12/12), không dùng ảnh hay tác phẩm của người khác. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'có thể đã sinh ra trước cả vua Quang Trung' đúng với khoảng 1500–1740 của nghiên cứu, có chữ 'có thể'. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: mục tiêu lõi thuỷ tinh thể + mốc thử bom; khán giả phổ thông; giọng thân thiện; CTA theo dõi. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Câu 1 = tiêu đề, khẳng định lạ, cá mập to ở khung 0; câu 2 tăng độ lạ (150 tuổi mới trưởng thành) chứ không giải thích; câu 3 biến thành câu hỏi 'làm sao biết?'. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Mạch bí ẩn: móc → câu hỏi → loại 2 cách sai (vòng đốt sống, chiều dài) → thu hẹp (thứ không đổi, trong mắt) → lời giải 5 bước → chốt quay lại câu móc. Tên cơ chế 'thuỷ tinh thể' xuất hiện ở S04-01 (≈ giây 37/73, sau nửa video) theo luật 12/12. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuỷ tinh thể giải thích ngay ('phần trong suốt giúp mắt nhìn rõ'); cacbon nói như 'dấu' trong nước biển, không dùng thuật ngữ đồng vị. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S05-02 quay lại câu móc với nghĩa mới; teaser chim bay không nghỉ; CTA kênh. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu hỏi và 'Nhưng khoan đã' tạo điểm nghỉ; timeline thêm nhịp thở giữa cảnh; mỗi 4–8 s có một câu hỏi mới. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đã đọc lại toàn bộ: chính tả, dấu đúng. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, xưng 'bạn' ngầm, dùng 'Nhưng khoan đã', 'Gợi ý', 'Vậy còn cách nào?' — văn nói. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số viết chữ (một trăm năm mươi, hai trăm bảy mươi hai, một nghìn chín trăm sáu mươi); pronunciation: Greenland → grin len, cacbon → các bon. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra (vòng gỗ vs đốt sống trơn, thước 1 cm nhích chậm, mặt cắt mắt lớp hành, biểu đồ cacbon vọt sau 1955, 28 bóng cá mập 3 con sáng). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Toàn bộ vẽ được bằng SVG phẳng: cá mập đã có, cảnh biển băng, sơ đồ đơn giản. |
