# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** sao-bien
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-17T19:58:56+07:00 · **Chốt:** 2026-12-17T19:58:57+07:00

## Kết luận: ❌ KHÔNG ĐẠT — điểm chất lượng 48/100

21 mục: 10 đạt, 0 trượt, 11 lỗi kiểm tra, 0 không áp dụng.

## ❗ Phải sửa trước khi đi tiếp

### DSN-A01 · [Chặn] Storyboard đúng định dạng chuẩn (schema)
- **Hiện trạng:** Kiểm tra 'yaml_schema' lỗi khi chạy: ScannerError: mapping values are not allowed here
  in "<unicode string>", line 8, column 195:
     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... 
                                         ^
- **Cách sửa:** Xem hiện trạng, sửa sản phẩm rồi duyệt lại.

### DSN-A02 · [Chặn] Không còn chỗ trống (TODO)
- **Hiện trạng:** Kiểm tra 'no_placeholders' lỗi khi chạy: ScannerError: mapping values are not allowed here
  in "<unicode string>", line 8, column 195:
     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... 
                                         ^
- **Cách sửa:** Xem hiện trạng, sửa sản phẩm rồi duyệt lại.

### DSN-A03 · [Chặn] Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng
- **Hiện trạng:** Kiểm tra 'storyboard_coverage' lỗi khi chạy: ScannerError: mapping values are not allowed here
  in "<unicode string>", line 8, column 195:
     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... 
                                         ^
- **Cách sửa:** Xem hiện trạng, sửa sản phẩm rồi duyệt lại.

### DSN-A04 · [Chặn] Tham chiếu asset / điểm nhìn / tiếng động hợp lệ
- **Hiện trạng:** Kiểm tra 'storyboard_refs' lỗi khi chạy: ScannerError: mapping values are not allowed here
  in "<unicode string>", line 8, column 195:
     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... 
                                         ^
- **Cách sửa:** Xem hiện trạng, sửa sản phẩm rồi duyệt lại.

### DSN-A05 · [Chặn] Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate)
- **Hiện trạng:** Kiểm tra 'storyboard_contrast' lỗi khi chạy: ScannerError: mapping values are not allowed here
  in "<unicode string>", line 8, column 195:
     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... 
                                         ^
- **Cách sửa:** Xem hiện trạng, sửa sản phẩm rồi duyệt lại.

### DSN-A06 · [Nghiêm trọng] Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene)
- **Hiện trạng:** Kiểm tra 'storyboard_palette' lỗi khi chạy: ScannerError: mapping values are not allowed here
  in "<unicode string>", line 8, column 195:
     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... 
                                         ^
- **Cách sửa:** Xem hiện trạng, sửa sản phẩm rồi duyệt lại.

### DSN-A07 · [Nghiêm trọng] Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc
- **Hiện trạng:** Kiểm tra 'storyboard_text' lỗi khi chạy: ScannerError: mapping values are not allowed here
  in "<unicode string>", line 8, column 195:
     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... 
                                         ^
- **Cách sửa:** Xem hiện trạng, sửa sản phẩm rồi duyệt lại.

### DSN-A08 · [Nghiêm trọng] Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10%
- **Hiện trạng:** Kiểm tra 'storyboard_safe_area' lỗi khi chạy: ScannerError: mapping values are not allowed here
  in "<unicode string>", line 8, column 195:
     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... 
                                         ^
- **Cách sửa:** Xem hiện trạng, sửa sản phẩm rồi duyệt lại.

### DSN-A11 · [Nghiêm trọng] Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện
- **Hiện trạng:** Kiểm tra 'storyboard_mascot' lỗi khi chạy: ScannerError: mapping values are not allowed here
  in "<unicode string>", line 8, column 195:
     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... 
                                         ^
- **Cách sửa:** Xem hiện trạng, sửa sản phẩm rồi duyệt lại.

## Nên cải thiện (không chặn cổng)

- **DSN-A09 Tiếng động không dày quá 5 cái mỗi 10 giây:** Kiểm tra 'storyboard_sfx_density' lỗi khi chạy: ScannerError: mapping values are not allowed here
  in "<unicode string>", line 8, column 195:
     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... 
                                         ^ → 
- **DSN-A10 Ảnh phác thảo khớp storyboard hiện tại:** Kiểm tra 'storyboard_preview_in_sync' lỗi khi chạy: ScannerError: mapping values are not allowed here
  in "<unicode string>", line 8, column 195:
     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... 
                                         ^ → 

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:51fb3b2826f7` |
| `01_script/script.yaml` | `d19461ca1f086515` |
| `00_brief/brief.yaml` | `889d1d968e77b4a8` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ⚠️ Lỗi kiểm tra | Kiểm tra 'yaml_schema' lỗi khi chạy: ScannerError: mapping values are not allowed here<br>  in "<unicode string>", line 8, column 195:<br>     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... <br>                                         ^ |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ⚠️ Lỗi kiểm tra | Kiểm tra 'no_placeholders' lỗi khi chạy: ScannerError: mapping values are not allowed here<br>  in "<unicode string>", line 8, column 195:<br>     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... <br>                                         ^ |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ⚠️ Lỗi kiểm tra | Kiểm tra 'storyboard_coverage' lỗi khi chạy: ScannerError: mapping values are not allowed here<br>  in "<unicode string>", line 8, column 195:<br>     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... <br>                                         ^ |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ⚠️ Lỗi kiểm tra | Kiểm tra 'storyboard_refs' lỗi khi chạy: ScannerError: mapping values are not allowed here<br>  in "<unicode string>", line 8, column 195:<br>     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... <br>                                         ^ |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ⚠️ Lỗi kiểm tra | Kiểm tra 'storyboard_contrast' lỗi khi chạy: ScannerError: mapping values are not allowed here<br>  in "<unicode string>", line 8, column 195:<br>     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... <br>                                         ^ |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ⚠️ Lỗi kiểm tra | Kiểm tra 'storyboard_palette' lỗi khi chạy: ScannerError: mapping values are not allowed here<br>  in "<unicode string>", line 8, column 195:<br>     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... <br>                                         ^ |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ⚠️ Lỗi kiểm tra | Kiểm tra 'storyboard_text' lỗi khi chạy: ScannerError: mapping values are not allowed here<br>  in "<unicode string>", line 8, column 195:<br>     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... <br>                                         ^ |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ⚠️ Lỗi kiểm tra | Kiểm tra 'storyboard_safe_area' lỗi khi chạy: ScannerError: mapping values are not allowed here<br>  in "<unicode string>", line 8, column 195:<br>     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... <br>                                         ^ |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ⚠️ Lỗi kiểm tra | Kiểm tra 'storyboard_sfx_density' lỗi khi chạy: ScannerError: mapping values are not allowed here<br>  in "<unicode string>", line 8, column 195:<br>     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... <br>                                         ^ |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ⚠️ Lỗi kiểm tra | Kiểm tra 'storyboard_preview_in_sync' lỗi khi chạy: ScannerError: mapping values are not allowed here<br>  in "<unicode string>", line 8, column 195:<br>     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... <br>                                         ^ |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Ghép thử 20 khung bằng SVG thật: mỗi khung một vật chính lớn giữa vùng an toàn (sao biển ôm vẹm ở khung 0, miệng có vòng đứt ở S01-02, ổ khoá + dấu hỏi ở S01-03, dạ dày thứ hai sáng ở S04-03, bộ não gạch chéo ở S05-01, ếch trong băng ở S05-05). |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời: S02-01 chân ống bám hai mảnh vỏ; S02-02 cơ khép vỏ đỏ nhấp nháy; S02-03 vỏ hé có vạch sáng; S03-01 tất lộn trái cạnh dạ dày lộn ra từ miệng; S03-02 góc trong vỏ thấy màng tràn qua khe; S04-02 vỏ rỗng, dạ dày thu về; S04-04 mười vỏ rỗng. Sao biển vẽ lại giống thật theo góp ý chủ dự án: năm cánh thon có mép sẫm, ba hàng gai sần, tấm lọc nước; khi ôm vẹm vẽ nhìn chếch (dẹt theo phối cảnh) nên vẫn rõ hình ngôi sao, chân ống thả từ mặt dưới xuống vỏ. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | whoosh khung 0; pop ở câu hỏi (Khỉ), khe hé, mười con, không não; bubble ở câu móc tiêu hoá bên ngoài; click nút theo dõi. Không quá 5 SFX mỗi 10 giây. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Phẳng có khối bằng gradient trong scene_palette, nét tròn, chữ thật trên tấm nền xanh đậm, nhãn loạt #17, Khỉ 3 lần + logo kết. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là từ khoá 2–5 từ (vd. 'hé một khe là đủ', 'nước biển thay máu'), không chép câu; khung 0 nói trọn ý khi tắt tiếng. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi cảnh là SVG sinh bằng canh.py, chuyển động bằng bob/twinkle/pulse_opacity theo lớp; bob giữ ax ≤ 14 px. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Hình tự vẽ; không nhân vật hay logo của người khác; Khỉ và logo là bộ nhận diện của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Mỗi đoạn 2,5–4,9 s là một khung mới, có lớp chuyển động (dạ dày phập phồng, chân ống co, chấm chảy); không khung tĩnh > 5 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Cùng hàm vẽ sao biển và vẹm cho mọi khung; nhìn chếch giữ cùng vị trí (vẹm trên đá giữa khung) từ S02-01 tới S02-03 và S04-02, chuyển cut trong cùng góc nhìn. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ⚠️ Lỗi kiểm tra | Kiểm tra 'storyboard_mascot' lỗi khi chạy: ScannerError: mapping values are not allowed here<br>  in "<unicode string>", line 8, column 195:<br>     ...  con vẹm, vẽ giống sao biển thật: cánh thon có mép sẫm, ba hàng  ... <br>                                         ^ |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
