# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** bo-namib
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-17T00:04:32+07:00 · **Chốt:** 2026-12-17T00:04:34+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:474ae7a252b2` |
| `01_script/script.yaml` | `e4e39ae249ad48e8` |
| `00_brief/brief.yaml` | `1196becc8bb6a47d` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 23 đoạn kịch bản đều được phủ kín bởi 23 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 23 khung, 25 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 23 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 23 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 8 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 23 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem 22 khung ghép thật (/tmp/ot/comp.png, /tmp/bn_c2.png): mỗi khung một vật chính lớn nhất — bọ chổng người (S01-01), ống đo mưa (S01-02), bọ + dấu hỏi (S01-03), lưới núi (S01-04), biển và sương (S02-01), lịch ô có giọt (S02-02), bọ chui lên (S03-01), mũi tên gió (S03-02), hàng bọ (S03-03), bọ nghiêng (S04-01), kính lúp (S04-02/03), giọt to (S05-01), chai nước (S05-02), hộp kính (S06), hai đồi (S07), lưới/bể (S08-01/02), bọ + lưới (S08-03), cá ngựa (S08-05). |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Đối chiếu từng khung với lời: S01-02 ống đo gần cạn = mưa chưa tới lóng tay; S02-01 biển lạnh bên trái, gió đẩy sương vào cồn; S04-03 đã sửa: giọt theo đường đứt xuống miệng bọ (miệng xám có hàm, trước đó nằm ngoài vòng kính nên bị cắt). Morocco chỉ ghi cùng nguyên lý, không nói học từ bọ. Hộp kính 4 loài khác màu, chỉ con chổng người có giọt. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | SFX: whoosh khung 0 (sương trôi), pop dấu hỏi + Khỉ S01-03, pop giọt lịch S02-02, pop 'biết trước sương' S03-01, pop giọt chạm miệng S04-03, pop Khỉ S05-02, pop số 6.300 lít S08-02 — đều gắn với lúc hình mới xuất hiện, không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Phẳng có khối: cồn cát chuyển cam→nâu với mặt khuất tối, cánh bọ gradient xám→navy có rãnh và vệt bóng, sương elip trắng trong suốt; nét tròn; đồng bộ với tập dứa. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá 2–4 từ (nghiêng 23 độ, 30% cân nặng, như uống 20 lít!, 6.300 lít mỗi ngày), không chép câu đọc. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Toàn bộ là SVG sinh từ canh.py/bo.py; chuyển động là bob/twinkle/pulse theo lớp và camera zoom, đều có trong bộ dựng. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Bọ, cá ngựa, lưới, chai, lịch đều vẽ gốc; không logo hay nhân vật có bản quyền; Khỉ là linh vật của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Đoạn dài nhất S06-01 ~5,7 s và S08-02 ~5,9 s có sương trôi, bọ nhún, giọt nhỏ xuống; khung 0 chuyển động ngay (sương + zoom_in). Mỗi 2–4 s đổi cảnh hoặc có phần tử mới. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Cùng một asset bọ (bo.py) ở mọi khung, cùng hướng quay phải; mạch không gian liền: biển → cồn cát đêm → đỉnh cồn → kính lúp vào lưng (zoom_through) → phòng thí nghiệm → núi Morocco → khép bằng bọ và lưới chung một làn sương. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-03-a:tham-hoi, S05-02-a:ngac-nhien, S08-02-a:vui-mung) và có mặt ở cảnh kết S08-06-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
