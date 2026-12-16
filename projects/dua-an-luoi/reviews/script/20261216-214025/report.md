# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** dua-an-luoi
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-16T21:40:25+07:00 · **Chốt:** 2026-12-16T21:40:27+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `4b2d08346a69fe7a` |
| `00_brief/brief.yaml` | `0b97e7a05ec6ee7b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 28 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 10 nguồn, 17 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 21 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 76.4s so với mục tiêu 85s (lệch 10%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 3 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định: bromelain là protease cắt đạm, làm mềm thịt, cắt đạm mucin của lớp nhầy miệng (SRC1); gelatin là đạm nên thạch không đông, dứa hộp được đun nóng làm enzyme biến tính (SRC2); dứa hộp không gây rát, nướng/luộc vì bromelain không chịu nhiệt (SRC3); làm mềm thịt dai bằng cách cắt collagen (SRC4); để lâu mặt thịt nhão (SRC5); kim tinh thể canxi oxalat chích miệng (SRC6); chưa ai biết chắc vì sao dứa có bromelain, giả thuyết chống côn trùng (SRC7); lớp nhầy dạ dày chặn pepsin (SRC8); tế bào lót dạ dày thay hết trong ba ngày (SRC9); tổn thương do bromelain tự hồi phục khi tế bào tái tạo (SRC10). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định gắn source_ids SRC1–SRC10; câu hỏi, câu kết, teaser, CTA, đoạn lặng không có khẳng định mới cần nguồn. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | 'Kéo', 'khung', 'khiên', 'áo ngoài' là hình ảnh so sánh; giả thuyết chống sâu bọ nói rõ 'các nhà khoa học vẫn chưa chắc', 'một giả thuyết'; 'thân sâu cũng làm từ đạm' là kiến thức sinh học cơ bản; 'lưỡi đỡ rát' không hứa hết hẳn. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung khoa học thực phẩm, không có nội dung cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên người hay hãng (Dole chỉ ở nguồn, không ở lời); nội dung sức khoẻ trung tính: lưỡi rát rồi tự lành, không khuyên dùng thực phẩm chức năng. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo/tài trợ; 'sữa' nói chung, không nhãn hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Mẹo uống sữa khi ăn quá cay là mẹo ăn uống thông thường có nguồn thử nghiệm (SRC5), không phải lời khuyên y tế; không nói về bệnh. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không có hình ảnh gây sợ; chuột và chim vẽ thân thiện. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ phẳng, không dùng ảnh thật. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Ăn dứa thì dứa cũng ăn bạn' là hình ảnh có cơ sở: bromelain cắt đạm lớp nhầy miệng (SRC1). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ kéo cắt đạm, thạch, lưỡi, nhiệt, mẹo nướng, vì sao cây có kéo, làm mềm thịt, dạ dày; CTA theo dõi. Ước tính 76,4 s (viết ngắn để tổng có nghỉ 1,1 s ≤ 90 s, theo bài học tập hồng hạc). |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Mở đầu 4 bước và bài học giữ chân: khung 0 đang chuyển động; câu đầu chắc chắn, đảo ngược ('dứa cũng đang ăn lại bạn'); bằng chứng thí nghiệm thạch tự làm được ở nhà 2,9 s; câu hỏi có mâu thuẫn (tươi và hộp) 6,0 s; lời hứa bất ngờ chạm người xem (dạ dày không tự tiêu hoá) 10,0 s; không lộ đáp án; câu trả lời đầu tiên 13,8 s; không đoạn đoán sai. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Chuỗi nhân quả, mỗi góc trả lời câu hỏi góc trước: vì sao tan thạch, rát lưỡi? → kéo cắt đạm (thạch là đạm, lớp nhầy là đạm, thêm kim tinh thể) → vì sao dứa hộp vô hại? nhiệt bẻ cong kéo → mẹo nướng → câu hỏi giữa video 36,6 s 'vì sao cây mang kéo?' (giả thuyết chống sâu) → người dùng kéo làm mềm thịt, ướp ngắn → lời hứa dạ dày 51 s: có kéo pepsin, lớp nhầy chặn, tế bào thay mới → miệng cũng tự lành → câu kết khép vòng 'dứa ăn bạn thật'. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Mỗi tầng có ví dụ đời thường (kéo, thạch, ướp thịt, khiên) + cơ chế (cắt liên kết đạm, nhiệt làm enzyme biến dạng, lớp nhầy chặn) + chứng cứ (thí nghiệm thạch, dứa hộp, số ba ngày) + hệ quả (lưỡi rát, mẹo nướng, ướp ngắn, lưỡi tự lành); thuật ngữ bromelain, gelatin, pepsin đọc phiên âm, giải thích ngay. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S06-01 khép câu mở ('dứa ăn bạn thật'); lặng 1 s S06-02; teaser tập #5 chuối theo cau_noi; CTA. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 10–20 âm tiết, không cắt vụn; nhịp ở chỗ đổi ý ('Còn dứa hộp', 'Nhưng vì sao cây dứa', 'Còn dạ dày?'). |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đã đọc lại toàn bộ: chính tả, dấu đúng. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Văn nói: 'Thủ phạm là', 'Mẹo cho bạn', 'Còn dạ dày?'. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số viết chữ (ba ngày); bromelain 'brô mê lanh', gelatin không đọc (thay bằng 'đạm'), pepsin 'pép xin'. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra (dứa cắn dở và kéo nhỏ, hai bát thạch, tươi và hộp, dạ dày dấu hỏi, kéo cắt chuỗi đạm, lưới thạch đứt, lớp nhầy mỏng dần, kim tinh thể, nồi đun và kéo cong, bát thạch đông, dứa nướng, cây dứa dấu hỏi, sâu và kéo, thịt ướp, đồng hồ và thịt nhão, kéo trong dạ dày, khiên nhầy, lưỡi lành, chuối và khí). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Vẽ được bằng SVG phẳng: module dứa mới (quả, lát, miếng cắn), kéo, bát thạch, lưỡi, dạ dày, thịt, sâu; dùng lại công thức cảnh bếp của kênh. |
