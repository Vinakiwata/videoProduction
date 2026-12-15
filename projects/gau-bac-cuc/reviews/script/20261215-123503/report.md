# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** gau-bac-cuc
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-15T12:35:03+07:00 · **Chốt:** 2026-12-15T12:35:04+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `d84e613bb21c42f7` |
| `00_brief/brief.yaml` | `5e5bd07c007aaca7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 21 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 6 nguồn, 13 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 15 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 51.8s so với mục tiêu 55s (lệch 6%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu: lông rỗng, trong suốt, trông trắng vì khoảng khí tán xạ mọi màu (SRC1 Library of Congress, SRC2 NOAA); da đen (SRC4); tảo mọc trong lông rỗng ở nơi ấm như vườn thú, gấu ngả xanh (SRC3, SRC4); giả thuyết lông dẫn ánh sáng xuống da (SRC5), Koon 1998 đo và bác bỏ (SRC6). Ví dụ đá bào và bọt xà phòng là cùng hiện tượng tán xạ mà SRC1 mô tả (so với tuyết). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định gắn source_ids SRC1–SRC6; teaser, CTA, đoạn lặng không có khẳng định cần nguồn. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Không nói lông 'phản quang' hay 'phát sáng'; không nói da đen hấp thụ nắng để sưởi (chưa có nguồn tốt). 'Ánh sáng gần như không đi xuống được' theo kết quả đo của Koon. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung sinh học, không có nội dung cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nhắc người thật. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo/tài trợ. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không có nội dung y tế/pháp lý/tài chính. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không có nội dung bạo lực. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ (gấu và sợi lông đã duyệt 15/12). |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Lông gấu Bắc Cực không hề có màu trắng' đúng với SRC1, SRC2 (lông không màu). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: mục tiêu lông rỗng tán xạ + gấu xanh; khán giả phổ thông; CTA theo dõi. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Câu 1 = tiêu đề, khẳng định lạ; câu 2 điều lạ thứ hai (da đen); câu hỏi chính 'sao lại thấy nó trắng tinh?' ở ~5 s. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Mạch: móc → da đen → câu hỏi → manh mối lạ (gấu hoá xanh) → giả thuyết ống hút bị đo bác bỏ → 2 ví dụ đời thường (đá bào, bọt xà phòng) → lời giải: lông rỗng đầy bọt khí như đá bào → khép manh mối gấu xanh (tảo) → chốt 'chỉ trông trắng' → ngắt 1 s → teaser → CTA. Không đoạn lý lịch. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Theo yêu cầu chủ dự án: giải thích bằng đá bào và bọt xà phòng, không dùng 'tán xạ', 'cáp quang'; giả thuyết sai nói bằng 'ống hút'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S05-01 quay lại câu móc; đoạn lặng 1 s S05-02 tách phần giới thiệu tập sau (chỉ đạo 15/12); teaser wombat (#13 theo thứ tự đã duyệt); CTA. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu ngắn, có '!' '?' và từ khoá tách nhịp ('da nó màu đen!', 'Sai!', 'trắng xoá!'). |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đã đọc lại toàn bộ: chính tả, dấu đúng. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Văn nói kiểu kể chuyện: 'Sai!', 'Cũng không.', 'Vậy đấy!'. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số viết chữ (một nghìn chín trăm chín mươi tám); không từ nước ngoài. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra (sợi lông trong suốt, da lộ đen, gấu xanh, ống hút + tia nắng, tia dừng, đá vỡ thành đá bào, bọt trắng, tia bật tứ phía, sợi lông đầy bọt khí, lùi ra thấy gấu, tảo trong lông). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Vẽ được bằng SVG phẳng: gấu, sợi lông đã có; đá, bọt, tia sáng đơn giản. |
