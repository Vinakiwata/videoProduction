# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** internet-duoi-day-bien
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-09T20:21:55+07:00 · **Chốt:** 2026-12-09T20:21:57+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:e7b03606a7eb` |
| `01_script/script.yaml` | `a90bd80722946345` |
| `00_brief/brief.yaml` | `200cfba3a77628b6` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 12 đoạn kịch bản đều được phủ kín bởi 12 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 12 khung, 17 asset, mọi tham chiếu hợp lệ. Asset chưa dùng: A-BINH-LUAN. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 13 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 13 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 5 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 12 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 11 SVG thật + 4 PNG linh vật (/tmp/ib/ghep.png) đủ 12 khung, mỗi khung một điểm nhìn chính: sợi cáp bọc giáp phát sáng lớn dưới đáy biển (móc), cận mặt bạn nhỏ gửi ảnh, hai bờ nối bằng cáp, ống nước cạnh khúc cáp, mặt cắt cáp, cáp đứt, năm tuyến cáp có dấu chéo, bạn nhỏ chờ mạng, tàu sửa cáp, lời mời bình luận, gấu nước, màn kết. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: dữ liệu đi qua cáp đáy biển giữa hai bờ (SRC1); cáp cỡ ống nước, sợi thuỷ tinh dẫn ánh sáng trong lõi (SRC2); năm tuyến cáp Việt Nam đều sự cố 2023 (SRC3, SRC4, SRC5); mạng chậm, lưu lượng giảm 3/4 (SRC3); tàu sửa cáp, sửa mất mấy tháng (SRC4). Không vẽ bản đồ, không đường biên quốc gia. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 5 SFX, mỗi cái gắn hành động: whoosh khung móc lúc lời vào; pop Khỉ ngạc nhiên S01-02; pop Khỉ thắc mắc S02-04 (móc giữa bài); pop Khỉ vui S04-01; click nút THEO DÕI. Không quá 5 trong 10 giây, không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn, bóng nhẹ; bạn nhỏ dùng chung head()/stand_kid() kiểu chủ dự án đã duyệt; cảnh dùng scene_colors; sơ đồ ≤ 4 màu nhận diện trên nền #0B3D91; không quá 2 sơ đồ liền nhau (S02-01 sơ đồ rồi cảnh; S02-03 sơ đồ rồi cảnh; S03-01 sơ đồ rồi cảnh; S04-02 sơ đồ rồi màn kết). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá, khung 0 theo luật mới: 'tin nhắn lặn dưới biển!' 4 từ 80 px, đặt trên vùng nước để không che bạn nhỏ; các chữ khác ≤ 5 từ ở 72 px, nhãn loạt 48 px; mọi chữ trên tấm nền xanh đậm, trong vùng an toàn (DSN-A05/A07/A08 đạt). |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (7 cảnh _src/canh.py, 6 hình ve_hinh.py + 4 PNG) và ghép đúng ô; chuyển động mềm: bong bóng tin nhắn và cá trôi, bạn nhỏ thở, xung sáng trên cáp nhấp nháy, giọt nước nhún, tia lửa chỗ cáp đứt nhấp nháy, tàu nhấp nhô, dấu chéo nhấp nháy, gấu nước trôi; vào bằng scale_in/pop/fade có ease. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: biển, cáp, điện thoại không thương hiệu, vườn, tàu, gấu nước, nút THEO DÕI tự vẽ; linh vật của kênh; không người thật, không thương hiệu. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 4,58 âm tiết/giây (tổng khoảng 36 s), 12 khung, không khung nào quá 5 s; 10 giây đầu đổi hình ở 2,0 / 5,1 / 8,9 s, có nhân vật ở khung móc, khung 2 và khung 4; móc giữa bài 'cáp đứt thì sao?' ở khoảng 14,3 s, trả lời ở S03 (khoảng 16,9–28 s). |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một bạn nhỏ áo cam cầm điện thoại xuyên suốt (bờ biển, cận mặt, mạng chậm, lời mời), một kiểu cáp bọc giáp xám (khung 0, vườn, cáp đứt, tàu sửa); cắt cứng ở 10 giây đầu, crossfade khi đổi ý; nhân quả một chiều: gửi → cáp → đứt → chậm → sửa. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-02-a:ngac-nhien, S02-04-a:tham-hoi, S04-01-a:vui-mung) và có mặt ở cảnh kết S04-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
