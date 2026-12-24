# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** wifi-xuyen-tuong
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-23T21:09:10+07:00 · **Chốt:** 2026-12-23T21:09:12+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 30 đạt, 0 trượt, 0 lỗi kiểm tra, 2 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `e6d43f71177cbaf7` |
| `00_brief/brief.yaml` | `729e8ecd269c3a00` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 20 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 7 nguồn, 12 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 14 đoạn giọng, tốc độ 4.44–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 52.5s so với mục tiêu 60s (lệch 12%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 2 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu nguồn tra 23/12/2026: S01-01, S01-02 ánh sáng đèn và sóng vô tuyến đều là bức xạ điện từ, không khác nhau về bản chất (SRC1 NASA), mọi sóng điện từ chạy với tốc độ ánh sáng (SRC2 NASA); S01-03, S02-03 sóng bị truyền qua, phản xạ hay hấp thụ tuỳ thành phần vật (SRC3 NASA), sóng Wi-Fi đi qua tường khá tốt (SRC4 Jisc); S02-01 ánh sáng nhìn thấy khoảng 400–700 nanomet, tức 0,0004–0,0007 mm (SRC3); S02-02 bước sóng = tốc độ ánh sáng / tần số (SRC2), 2,4 GHz (SRC4) cho khoảng 12,5 cm; S03-01, S03-02 tường dày, bê tông, kim loại, gương làm yếu sóng (SRC5 Cisco); S04-01 phần lớn lò vi sóng phát trong cùng dải 2,4 GHz với Wi-Fi (SRC7), lò dùng sóng vi ba (SRC6 EPA); S04-02 lò được chế tạo để sóng không thoát ra (SRC6); S04-03 bật lò vi sóng có thể làm mất kết nối ở dải 2,4 GHz (SRC4), thử nghiệm giảm thông lượng hơn 85% khi đứng gần (SRC7). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi khẳng định kỹ thuật có source_ids; 7 nguồn có tiêu đề, URL, ngày tra 23/12/2026; nguồn chính là NASA, EPA, hướng dẫn kỹ thuật của Jisc (Đại học Loughborough) và Cisco. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá không sai: S02-02 nói 'khoảng mười hai xăng ti mét' cho dải 2,4 GHz (dải 5 GHz khoảng 6 cm, không nói để giữ một con số); S02-03 nói 'gạch và gỗ… cho Wi-Fi đi qua, chỉ yếu đi một chút' đúng với 'đi qua tường khá tốt', không nói qua hoàn toàn; S04-03 nói 'có thể chập chờn', không khẳng định luôn luôn; 'khắc tinh' là cách nói của việc kim loại chặn mạnh nhất. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không nội dung cấm; chủ đề công nghệ đời thường. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên người hay hãng; không bịa phát ngôn. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo; không nêu tên hãng bộ phát hay lò vi sóng; is_advertising false. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dữ liệu cá nhân, không người thật. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không thuộc y tế, pháp lý, tài chính; không nói về tác hại sức khoẻ của sóng. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không vi phạm nguyên tắc cộng đồng; không hướng dẫn tháo lò vi sóng hay việc nguy hiểm. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ; bộ phát và lò vi sóng vẽ chung chung, không logo. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Wi-Fi là ánh sáng mà mắt bạn không nhìn thấy' được trả lời ở S01-02 (cùng loại sóng điện từ), giải thích ở S02 và chốt ở S05-01. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief: cùng là sóng điện từ (S01-02), khác độ dài sóng và vật liệu chặn hay cho qua tuỳ độ dài sóng (S02), kim loại và bê tông cốt thép chặn (S03), lò vi sóng cùng dải (S04), CTA và tập sau (S05). |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Mở đầu theo luật giữ chân: S01-01 nói với 'bạn' một điều nghe như sai (Wi-Fi là ánh sáng); S01-02 cụ thể hoá; S01-03 câu hỏi nghịch lý và hứa chỗ có đáp án ('độ dài của mỗi con sóng') trước giây 12. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Mạch: móc → so độ dài sóng (ánh sáng nhỏ hơn 0,001 mm, Wi-Fi cỡ bút chì) → vật liệu cho sóng dài qua → khắc tinh kim loại → 'Lạ hơn nữa' lò vi sóng (móc lại giữa video) → chốt → tập sau. Mỗi cảnh một ý. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ có hình so sánh: 'sóng điện từ' đi kèm hai con sóng chạy song song; 'độ dài sóng' đi kèm thước mi li mét và cây bút chì; không dùng 'tần số', 'GHz' hay 'bước sóng' trong lời. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S05-01 trả lời câu móc ('ánh sáng có sóng thật dài, đủ dài để đi qua bức tường'); tập sau theo danh sách loạt; CTA theo tên kênh mới "Theo dõi Khỉ Hỏi Vì Sao để không lỡ tập sau nhé!". |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Khoảng lặng 0,6 s trước tập sau; đoạn dài nhất S02-03 và S01-03 khoảng 6 s, sẽ chia khung theo ý. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc 14 đoạn lời: chính tả và dấu đúng; số viết bằng chữ ('một phần nghìn', 'mười hai xăng ti mét'). |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, kiểu nói ('Nhưng Wi-Fi cũng có khắc tinh: kim loại.', 'Lạ hơn nữa:'). |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | meta.pronunciation: Wi-Fi 'oai phai', Shorts 'sót'; không ký hiệu trong lời đọc. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc; được phép na. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mô tả hình đủ để vẽ: nhà cắt đôi với đèn và bộ phát, hai con sóng chạy song song, kính lúp và thước mi li mét, sóng cạnh bút chì, tường gạch và cửa gỗ, tường bê tông lưới thép, lò vi sóng mặt cắt, điện thoại có vòng quay chờ. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình 2D vector phẳng; thiết bị vẽ chung chung, không logo. |
