# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** bach-tuoc-tim
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-17T10:15:54+07:00 · **Chốt:** 2026-12-17T10:15:55+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:9faf4c6a2a0c` |
| `01_script/script.yaml` | `11532e3cd3e09f7a` |
| `00_brief/brief.yaml` | `29d15d38ef240fd3` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 25 đoạn kịch bản đều được phủ kín bởi 25 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 25 khung, 26 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 25 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 25 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 9 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 25 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Ghép đủ 24 khung bằng hình thật (/tmp/bt_c1.png, /tmp/bt_c2.png, sau đó ghép lại các khung đã sửa). Mỗi khung một vật chính lớn nhất: bạch tuộc lao (S01-01), màn máy đo (S01-02), tim mờ trong thân (S01-03), kính lúp trên thân (S02, S04-01, S04-04, S05-02), trái tim máu dâng (S02-03), cột đỏ (S04-02), đôi chân đạp ống nước (S04-03), thanh ô xi (S06), hai nửa bơi/bò (S07-03), mực đen (S08-01), cá ngựa (S08-04). |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Đối chiếu từng khung với lời: tia nước phụt ra phía sau, thân lao về trước (đã sửa, bản đầu tia nước bị đặt phía trước thân); kính lúp đặt trên thân, thấy hai tim nhỏ cạnh mang và tim lớn ở giữa đúng SRC3; mạch về tim bị ép dẹt; tim chính xẹp, viền đứt khi không đầy; vòi chỉ còn vài giọt và dấu X khi bị đạp lên ống (đã sửa, bản đầu vòi vẫn chảy); máy đo phẳng ở S04-04, nhấp nhô lại ở S05-02. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | SFX: whoosh khung 0 (bạch tuộc lao), pop Khỉ S01-03, pop '3 quả tim' S02-01, whoosh 'lao tới' S03-02, pop ống nước S04-03, pop 'không chết!' S05-01, pop Khỉ S07-02 và S08-02, click nút theo dõi; mỗi âm gắn với lúc hình mới vào, không quá 5 âm trong 10 s. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Phẳng có khối như tập bọ Namib: thân bạch tuộc gradient cam → đỏ → đỏ sẫm, có đốm và vệt sáng, tay 3 lớp nét có giác hút; nước biển có tia nắng; đáy cát chuyển màu. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá 2–5 từ (3 quả tim, đầy máu mới bóp, mạnh gấp 20–40 lần, chỉ vài mét, bơi: ngừng / bò: khoẻ). DSN-A07 SẠCH sau khi rút gọn 3 nhãn và kéo dài 2 câu. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Toàn bộ là SVG từ canh.py/bt.py; chuyển động lớp bob/pulse/twinkle và camera zoom_in/zoom_through đều có trong bộ dựng. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Bạch tuộc, cá, cá ngựa, ống nước đều vẽ gốc; không logo hay nhân vật có bản quyền; Khỉ là linh vật kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 chuyển động ngay (bạch tuộc lao, tia nước nhấp nháy, máy quay phóng). Đoạn dài nhất S02-02 ~4,9 s có chấm máu chạy qua mang; mọi khung khác ≤ 4,4 s, có lớp động. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Cùng một con bạch tuộc (bt.py) và cùng một mặt cắt trong kính lúp ở S02-01, S02-02, S04-01, S04-04, S05-02 (zoom_through đi vào thân); hướng bơi thống nhất sang phải; ống nước là ví dụ đời thường duy nhất rồi quay lại kính lúp. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-03-a:tham-hoi, S07-02-a:ngac-nhien, S08-02-a:vui-mung) và có mặt ở cảnh kết S08-05-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
