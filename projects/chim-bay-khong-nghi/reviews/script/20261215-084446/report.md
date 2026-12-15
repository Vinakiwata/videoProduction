# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** chim-bay-khong-nghi
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-15T08:44:46+07:00 · **Chốt:** 2026-12-15T08:44:48+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `6523d4f6326f1044` |
| `00_brief/brief.yaml` | `22f8d576e98015fb` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 22 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 5 nguồn, 15 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 17 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 65s so với mục tiêu 70s (lệch 7%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng số: 13.560 km, 5 tháng tuổi, 11 ngày 1 giờ, ăn 2 tháng ở Alaska, chim trống có thể to gấp đôi (SRC1 Guinness); không nghỉ được trên mặt nước (SRC2 Te Ara), không có màng chân (SRC5 BirdLife Tasmania); va vào trạm ra đa 1998, mề/gan/thận/ruột teo, tim và cơ ngực giữ khoẻ, mỡ tới 55% khối lượng, nội tạng mọc lại (SRC3); trung bình 485 g → 215 g (SRC4, ghi rõ 'trung bình'). Lời nói 'hơn mười ba nghìn ki lô mét' khớp 13.560 km. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định gắn source_ids SRC1–SRC5; teaser và CTA không có khẳng định cần nguồn. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Không đưa ý 'ngủ nửa não' (chưa có nguồn đo trên loài này); không nói chim tự 'ăn' nội tạng; 'béo lên gần gấp đôi' theo SRC1 ('có con'). |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung sinh học, không có nội dung cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nhắc người thật. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo/tài trợ. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không có nội dung y tế/pháp lý/tài chính. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Chim chết vì va trạm ra đa chỉ nhắc như nguồn dữ liệu khoa học, hình là mái vòm và kính lúp, không vẽ xác chim. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ (chim choắt đã duyệt 15/12). |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề '13.560 km không hề đáp xuống' đúng với kỷ lục Guinness. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: mục tiêu mỡ + nội tạng teo; khán giả phổ thông; giọng thân thiện; CTA theo dõi. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Câu 1 = tiêu đề, khẳng định lạ có con số; câu 2 là điều lạ thứ hai (5 tháng tuổi), không giải thích; câu hỏi chính 'lấy sức từ đâu' ở ~7,5 s (trước giây 8). |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Mạch: móc → điều lạ 2 → câu hỏi → loại 2 giả thuyết (ăn dọc đường, đậu trên biển) → 2 manh mối (ăn 2 tháng, trạm ra đa 1998) → lời giải 5 bước (mỡ, nội tạng teo, giữ tim, đốt mỡ, 485 → 215 g) → mọc lại → chốt quay lại câu móc. Không đoạn lý lịch; cơ chế 'mỡ' ở ~32,6 s/65 s (50%). |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ đơn giản (mề, gan, thận, ruột; 'đốt mỡ như đốt xăng'). |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S05-02 quay lại 'chú chim 5 tháng tuổi… vượt Thái Bình Dương'; teaser bướu lạc đà (#10 theo thứ tự đã duyệt); CTA. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Hai câu hỏi tu từ ở S02 có ngừng; câu hỏi mới mỗi 4–6 s ở nửa đầu. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đã đọc lại toàn bộ: chính tả, dấu đúng. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, văn nói ('ư?', 'Manh mối đầu tiên'). |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số viết chữ (mười ba nghìn, năm tháng, mười một ngày, một nghìn chín trăm chín mươi tám, bốn trăm tám mươi lăm gam); 'ra đa' viết theo cách đọc; không từ nước ngoài ngoài 'Alaska' (đã đọc đúng ở tập ếch). |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra (đường bay vẽ ra ngay khung 0, lịch 11 ngày lật, biển không đảo, chân không màng, chim phồng to, mái vòm ra đa, mặt cắt mỡ vàng, nội tạng co, thanh mỡ vơi, cân 485 → 215 g). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Vẽ được bằng SVG phẳng: chim đã có (đứng, bay), biển, bãi bùn, mặt cắt đơn giản. |
