# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** meo-keu-meo-voi-nguoi
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-29T00:05:26+07:00 · **Chốt:** 2026-12-29T00:05:27+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 29 đạt, 0 trượt, 0 lỗi kiểm tra, 3 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `4ca5cac64951a000` |
| `00_brief/brief.yaml` | `407613e83a56d1b0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 26 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 11 nguồn, 17 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 20 đoạn giọng, tốc độ 4.40–4.55 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 64.6s so với mục tiêu 65s (lệch 1%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Kiểm 11 khẳng định với nguồn tra 29/12/2026. S01-01, S02-03: mèo với mèo hiếm kêu meo (SRC1 ASPCA, SRC2 Nicastro 2004, SRC3 Sci Rep 2025), lời nói 'gần như'. S01-02 đuôi dựng là thân thiện (SRC4 iCatCare). S01-04 mèo hoang phần lớn không kêu meo, trừ với người chăm quen (SRC2), lời ghi 'không ai nuôi'. S02-01, S02-02 mèo con kêu khi đói, lạnh (SRC1), khi bị tách (SRC3). S03-02 kêu vì được việc (SRC1). S03-03 vai mẹ là ý kiến nhà nghiên cứu (SRC11). S04-01, S04-02 thành phần khoảng 380 Hz gần tiếng khóc trẻ nhỏ, người chưa nuôi mèo thấy gấp và khó chịu hơn (SRC5, SRC6). S04-03 4,3 so với 1,8 tiếng trong 100 giây, tỉ lệ 2,4 lần, 31 mèo (SRC7, SRC8). S05-01 đoán vượt mức ngẫu nhiên chỉ với mèo nhà mình, 10 chủ (SRC9). S05-05 quạ nhớ mặt nhiều năm (SRC10). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định đều có source_ids; 11 nguồn có tiêu đề, URL, ngày tra. Riêng số 4,3 và 1,8 lấy qua ScienceAlert vì toàn văn Ethology cần đăng nhập; bản tóm tắt ở trang Đại học Ankara xác nhận 31 mèo. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Không nói 'chỉ' hay 'không bao giờ'; S04-01 nói 'có con', không gán cho mọi mèo; S04-03 nói 'nghiên cứu nhỏ', S04-04 'có thể'; S05-01 'thử nghiệm nhỏ'; S03-03 'có nhà nghiên cứu cho rằng'. S05-02 nói gọn 'là tiếng gọi mẹ' sau khi S03-03 đã nêu đó là cách giải thích. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung giáo dục về động vật, không có nội dung bị cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên người, không gán lời; chỉ nêu 'một nghiên cứu nhỏ ở Thổ Nhĩ Kỳ', có nguồn. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ➖ Không áp dụng | Không quảng cáo, is_advertising false, không giới thiệu sản phẩm. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có thông tin cá nhân của ai. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không có lời khuyên y tế, pháp lý hay tài chính; S05-03 chỉ gợi ý quan sát chỗ mèo đứng. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Phù hợp trẻ em, không thử thách nguy hiểm, không hướng dẫn gây hại động vật. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Mèo, người, nhà cửa tự vẽ; không dùng nhân vật mèo có bản quyền, không logo. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề khớp S01-01 và được trả lời ở S02 đến S03, chốt ở S05-02; dùng 'gần như', không tuyệt đối hoá. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief: nghịch lý (S01), tiếng gọi mẹ (S02), người đáp lời (S03), việc làm được (S05-03), tập sau và CTA (S05-05, S05-06); giọng thân thiện, câu về chủ nam nhẹ nhàng, có 'có thể'. |
| SCR-Q02 | Chất lượng | Mở bằng một vấn đề gây tò mò, giữ kín đáp án tới sau giây 15 | Nghiêm trọng | Claude | ✅ Đạt | Câu vấn đề S01-01 'Hai con mèo sống chung một nhà gần như không kêu meo với nhau'. Căng thêm: S01-03 bạn mở cửa thì nó kêu, S01-04 mèo hoang gần như chẳng kêu. Câu hỏi S01-05 ở khoảng 11,4 s. Manh mối 'mèo con' bắt đầu ở 14,5 s, cơ chế 'mẹ nghe thấy' ở 16,5 s, đáp án về người ở 24,5 s. Mở tiếp: 'Trừ một trường hợp' ở 22,5 s, 'Lạ hơn nữa' ở 30,7 s. S05-02 trả trọn vấn đề. Mốc 14,5 s sát ngưỡng 15 s nhưng câu ấy chưa phải đáp án. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | S01 nghịch lý; S02 tiếng meo là của mèo con; S03 người đáp lại nên tiếng ấy còn; S04 mèo chỉnh tiếng kêu tinh vi tới đâu; S05 kết luận và việc làm được. Cầu nối: 'Hồi bé thì khác', 'Trừ một trường hợp', 'Nên', 'Lạ hơn nữa', 'Vậy'. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không có thuật ngữ; 'tiếng gừ gừ' là lời thường, tần số thay bằng so sánh với tiếng trẻ con khóc. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | S05-02 nhắc lại ý chính trong một câu, S05-03 cho việc làm được, CTA một câu. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Có 1 giây lặng trước tập sau; S03-01 ngắn 2 s làm điểm rơi; S04-01 đến S04-03 dày thông tin nhất, xen S04-04 nhẹ và hài. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc 20 đoạn lời: không thấy lỗi chính tả hay dấu; câu tỉnh lược 'Kêu là được việc' đúng khẩu ngữ. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu dài nhất là S04-03, 21 âm tiết; còn lại phần lớn dưới 18; không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Lời đọc không có từ nước ngoài, viết tắt hay chữ số; 'Thổ Nhĩ Kỳ' là tên đã Việt hoá. Số 4,3 và 1,8 chỉ nằm trên màn hình. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi đoạn nêu vật chính, chuyển động và điều cần nhận ra, ví dụ S01-01 hai mèo đối mặt miệng ngậm, S03-02 ba nhịp bát, cửa, tay vuốt, S04-02 hai nét sóng gần trùng. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là mèo, người, đồ vật và nét sóng vẽ 2D, không cần quay thật. |
