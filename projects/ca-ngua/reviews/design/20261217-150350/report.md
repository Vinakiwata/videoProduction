# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** ca-ngua
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-17T15:03:50+07:00 · **Chốt:** 2026-12-17T15:03:52+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:600997685777` |
| `01_script/script.yaml` | `aac46db76a830df8` |
| `00_brief/brief.yaml` | `296d2fc4da164088` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 20 đoạn kịch bản đều được phủ kín bởi 20 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 20 khung, 24 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 20 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 20 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 7 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 20 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Ghép đủ 19 khung bằng hình thật (/tmp/cn_c1.png, /tmp/cn_c2.png, rồi ghép lại 2 khung đã sửa). Mỗi khung có một vật chính lớn nhất: bố đẻ con (S01-01/02), bố mẹ và dấu hỏi (S01-03), vòng đứt quanh túi (S01-04), dòng trứng (S02-01), mặt cắt túi (S03), chấm hormone + bình sữa (S04-01), hai chuỗi gene (S04-02), lịch hai ngày (S05-02), vòng thay phiên (S05-03), cá lớn (S06-01), sao biển (S06-04). |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Đối chiếu từng khung với lời và giải phẫu: cá ngựa nhìn nghiêng thấy một mắt, mõm chúi xuống, mũ gai, đuôi cuộn; bố có túi, mẹ bụng thon. Đã sửa: cá con lúc đầu tuôn ra quanh mõm (sai: như nhả từ miệng), nay tuôn từ miệng túi toả sang phải; dòng trứng lúc đầu quá nhỏ và khuất sau thân mẹ, nay đi theo vòng cung từ ống của mẹ vào miệng túi bố; chữ S01-04 đè đầu cá và Khỉ S04-01 che bình sữa đã dời. Mặt cắt túi: mạch đỏ, xanh quanh trứng; phôi lớn dần ở cảnh dinh dưỡng. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | SFX: whoosh khung 0 (đàn cá con tuôn), pop Khỉ S01-03, pop dòng trứng S02-01, pop dinh dưỡng S03-03, pop Khỉ S04-01 và S06-02, click nút theo dõi; mỗi âm gắn với lúc hình mới vào. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Phẳng có khối như các tập trước: thân cá ngựa gradient tâm sáng, túi gradient cát–cam có vệt sáng, đốt thân và vây vẽ nét mảnh; thành túi mặt cắt chuyển màu nhiều lớp. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là từ khoá 2–5 từ; chữ khung 0 'bố đang đẻ con' nói trọn ý câu móc khi tắt tiếng (bài học số liệu Facebook 17/12). |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | SVG từ canh.py/cn.py; chuyển động lớp bob/pulse/twinkle, camera zoom_in và zoom_through từ túi vào mặt cắt đều có trong bộ dựng. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình vẽ gốc; không nhân vật có bản quyền; Khỉ là linh vật kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 chuyển động ngay (đàn cá con tuôn, máy quay phóng). Đoạn dài nhất S06-01 và S06-02 ~4,2 s có cá lớn lướt, tim đập; các khung khác ≤ 4,0 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Cùng hai con cá ngựa (cn.py) xuyên suốt; vòng đứt quanh túi ở S01-04 dẫn sang zoom_through vào mặt cắt túi S03-01; mặt cắt giữ cùng vị trí 6 quả trứng ở 4 khung liền. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-03-a:tham-hoi, S04-01-a:ngac-nhien, S06-02-a:vui-mung) và có mặt ở cảnh kết S06-05-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
