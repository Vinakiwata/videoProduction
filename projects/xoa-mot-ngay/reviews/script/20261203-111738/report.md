# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** xoa-mot-ngay
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-03T11:17:38+07:00 · **Chốt:** 2026-12-03T11:17:40+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `ade7faea95517f42` |
| `00_brief/brief.yaml` | `7647225fa0d0db78` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 32 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 11 nguồn, 20 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 25 đoạn giọng, tốc độ 4.33–4.47 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 100.4s so với mục tiêu 110s (lệch 9%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 4 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: bỏ thứ Sáu 30/12/2011, UTC−11 → UTC+13 (Wikipedia Time in Samoa SRC1); tụ quanh tháp đồng hồ ở Apia, lệch 23/21 giờ, đường đổi ngày không do hiệp ước (EarthSky SRC2); 'mất hai ngày làm việc mỗi tuần' (HuffPost SRC3); vẫn trả lương, ngân hàng không tính lãi (Al Jazeera SRC4); Tokelau nhảy theo (timeanddate SRC5); 1892 sống 4/7 hai lần, 2011 chuyển lại (Britannica SRC6, Đại học Utrecht SRC7); Philippines bỏ 31/12/1844 (Pacific Standard SRC8); 119 năm (AP SRC9); 186.000 dân (The Scotsman SRC10); Samoa Chủ nhật thì bên kia thứ Hai (AFP qua Arab News SRC11). Không khẳng định nào thiếu nguồn. Đã bỏ con số 775 người sinh ngày 30/12 (một nguồn). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 11 nguồn: Britannica, tài liệu của Đại học Utrecht (R. H. van Gent), hãng tin AP và AFP, Al Jazeera, The Scotsman, HuffPost, Pacific Standard, EarthSky, timeanddate.com, Wikipedia cho múi giờ. Mỗi đoạn chứa khẳng định có source_ids. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc của nguồn: 'chưa tới hai trăm nghìn dân' (186.000), 'sớm hơn gần trọn một ngày' (21–23 giờ), 'Thủ tướng nói' (lời trích), 'thương nhân Mỹ thuyết phục' (hãng buôn Mỹ); không nói 'đầu tiên trên thế giới đón năm mới'. 'Xóa một ngày' được nói rõ: đồng hồ chạy liền, chỉ tên ngày bị bỏ. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân: Thủ tướng và nhà vua Samoa chỉ nhắc chức danh, đúng lời nguồn; không bình luận chính trị. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ (is_advertising false); không nêu hãng, sản phẩm. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật: Thủ tướng, nhà vua không vẽ chân dung; nhân vật là người hoạt hình chung chung (bạn nhỏ, đám đông, nhân viên). |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế, pháp lý, tài chính; chuyện trả lương chỉ thuật lại quyết định năm 2011. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; nội dung tích cực, tôn trọng Samoa, phù hợp mọi lứa tuổi. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết, diễn đạt lại thông tin; hình sẽ tự vẽ (tờ lịch, bản đồ Thái Bình Dương giản lược, tháp đồng hồ, đảo, thuyền buồm, bánh sinh nhật); không ảnh, cờ hay chân dung thật; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Có nước từng xóa mất 1 ngày khỏi lịch' được trả đủ: nước nào (Samoa, và Tokelau, Philippines), ngày nào (thứ Sáu 30/12/2011), vì sao (đường đổi ngày, lệch với Úc và New Zealand), xóa thế nào (giờ không mất, chỉ tên ngày) và hệ quả. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ các ý của mục tiêu — 29/12 → 31/12/2011; đường đổi ngày không do hiệp ước; lệch gần một ngày, mất hai ngày làm việc; vẫn trả lương, sinh nhật 30/12, Tokelau; 4/7/1892 hai lần; câu hỏi bình luận và CTA đúng brief.cta. Ước tính 100,4 s (25 đoạn giọng ở 4,47 âm tiết/giây + 1 s ảnh bìa) trong ±15% của 110 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: ảnh bìa 'CÓ NƯỚC XÓA MẤT 1 NGÀY?' + whoosh; câu đầu đặt người xem vào tình huống ('Hãy tưởng tượng bạn đi ngủ tối thứ Năm, rồi thức dậy đã là thứ Bảy'), câu hai lật ('Không phải bạn ngủ quên. Cả đất nước đã xóa ngày thứ Sáu'), câu ba khẳng định là chuyện thật. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 6 cảnh: móc → chuyện gì → vì sao → hệ quả → cú lật → kết. Cầu nối: 'Không phải', 'Chuyện này có thật', 'Nửa đêm', 'Đồng hồ điểm', 'Vì sao lại…? Vì', 'Trước đó', 'Nhưng', 'nên', 'Chỉ', 'Bất ngờ nhất là', 'Để lùi lại', 'Một trăm mười chín năm sau', 'Và… không phải nước đầu tiên'. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ khó: chỉ một thuật ngữ 'đường đổi ngày quốc tế', giải thích ngay ('một đường tưởng tượng giữa Thái Bình Dương', 'đi qua về phía tây thì lịch cộng thêm một ngày'); không dùng 'UTC', 'múi giờ cộng mười ba'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chuyện có thật dễ kể lại, chi tiết đời thường (lương ngày không tồn tại, sinh nhật biến mất, đảo bên cạnh nhảy theo), cú lật 1892 đối xứng (thêm một ngày rồi trả lại), chốt bằng ý đáng nhớ 'lịch là quy ước con người đặt ra'; câu hỏi bình luận vui, dễ trả lời. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Ảnh bìa im lặng 1 s. Câu ngắn tạo nhịp: 'Không phải bạn ngủ quên.', 'Chỉ cái tên thứ Sáu bị bỏ qua.'; câu hỏi tạo ngừng ('Vì sao lại xóa một ngày?', 'bạn sẽ chọn ngày nào?'); đếm ngược ở tháp đồng hồ tạo cao trào. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ script.md: chính tả, dấu đúng ('quốc đảo', 'tưởng tượng', 'thuyết phục', 'quốc khánh', 'quy ước'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; từ nói hằng ngày ('đi ngủ', 'thức dậy', 'ngủ quên', 'làm ăn', 'nhảy theo', 'mất trắng'). Câu dài nhất khoảng 32 âm tiết (S05-05) có dấu hai chấm và phẩy ngắt. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Mọi số viết bằng chữ ('hai nghìn không trăm mười một', 'hai mươi chín tháng mười hai', 'ba mươi mốt', 'một nghìn tám trăm chín mươi hai', 'bốn tháng bảy', 'một trăm mười chín năm'). Tên nước ngoài có cách đọc trong meta.pronunciation, viết rời âm tiết: Samoa 'xa mô a', Tokelau 'tô kê lau', New Zealand 'niu di lân', Philippines 'phi líp pin'. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc; giọng thân thiện, nghiêm túc vừa phải; nhấn bằng câu hỏi, cú lật, đếm ngược. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng chính + chuyển động + điều cần nhận ra, vd. S01-01 lịch trên tường đổi từ thứ Năm sang thứ Bảy (một ngày biến mất); S02-03 pháo hoa, tờ lịch lật thẳng từ 29 sang 31 (nhảy cóc); S03-01 đường đổi ngày được vẽ ra trên bản đồ (đường tưởng tượng); S03-05 hai lịch tuần lệch nhau (mất ngày làm việc chung); S05-03 hai tờ 4/7 giống hệt (một ngày hai lần); S05-04 cán cân cân bằng (trả lại ngày). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: tờ lịch, lịch tuần, bản đồ Thái Bình Dương giản lược (không ranh giới chính trị chi tiết), tháp đồng hồ, đảo, thuyền buồm, bánh sinh nhật, cán cân, bạn nhỏ và người hoạt hình; Khỉ và logo dùng PNG của kênh. Không người thật, không cờ, không logo hãng. |
