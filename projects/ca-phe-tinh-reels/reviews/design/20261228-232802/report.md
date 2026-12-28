# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** ca-phe-tinh-reels
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-28T23:28:02+07:00 · **Chốt:** 2026-12-28T23:28:04+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

22 mục: 22 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:39dcb39719a3` |
| `01_script/script.yaml` | `45f93feacc718a16` |
| `00_brief/brief.yaml` | `9937c514168f8759` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 20 đoạn kịch bản đều được phủ kín bởi 20 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 20 khung, 23 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 20 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 20 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 3 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 20 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Đã xem storyboard.png (20 khung) và tờ ghép bằng hình thật (18 cảnh SVG đã vẽ, ở 540 px): mỗi khung một focal là cảnh toàn khung. S01-01 ly phin cà phê chiếm khoảng 45% chiều cao khung ở giữa; S01-02 cân nghiêng về chuối; S01-03 hai bạn trái tỉnh/phải ngáp; S02-03 ổ khoá sáng có chìa; S03-01 hai chìa lớn trên dưới; S04-01 người gục ngủ và đồng hồ; S05-02 mũi tên vàng từ ly tới giường. Không khung nào có hơn 2 thứ tranh chú ý. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời và đúng khoa học: S01-01 ly cà phê đen không sữa ('cà phê đen… hai calo'); S01-02 cân nghiêng về chuối 105 calo; S01-03 người uống cà phê mở mắt, người ăn chuối ngáp; S02-01 pin trong đầu vẫn đầy khi phong bì báo mệt bay tới ('không phải cạn năng lượng, là một lời nhắn'); S02-02 chìa vàng nhiều dần theo đồng hồ ('cả ngày bạn thức'); S02-03, S02-04 chìa cắm làm ổ sáng (chất gắn thụ thể); S03-02, S03-03 chìa nâu cắm vừa nhưng ổ không sáng, chìa vàng đứng chờ (chất đối kháng); S04-02 chổi dọn bớt chìa vàng khi ngủ, chìa nâu rơi vào ổ trống; S04-03 chìa nâu rơi ra, chìa vàng cắm lại, ổ sáng ('chờ caffeine hết'); S05-01 ly vơi còn nửa theo đồng hồ; S05-02 ly buổi chiều → giường buổi tối, 6 tiếng. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 3 SFX có lý do: pop khung 0 cùng ly cà phê và chữ '2 calo', pop khi nhãn tập sau hiện, pop khi nút THEO DÕI hiện; mật độ ≤ 2 mỗi 10 s; không đè từ khoá (pop khung 0 trước khi lời bắt đầu). |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Theo style kênh và luật kín khung: mọi khung tràn bốn mép (góc bàn có kệ sách sát mép trên, bàn gỗ với sổ, bút, tẩy sát mép dưới; bên trong não có sợi thần kinh sát mép trên và tế bào, hạt sát mép dưới; phòng tối có kệ, đèn, giường); chữ trên tấm nền xanh đậm; Khỉ 3 lần; màn kết có logo + nút. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là nhãn ngắn ≤ 5 từ, không chép câu lời: '2 calo', '105 calo', 'tỉnh hẳn?', 'lấy gì làm bạn tỉnh?', 'một lời nhắn', 'adenosine', 'chìa và ổ khoá', 'mệt rồi!', 'chìa giả', 'lời nhắn bị chặn', 'chặn lời nhắn mệt', 'cà phê + ngủ 15 phút', 'dọn bớt chìa cũ', 'chỉ bị hoãn', '5 tiếng còn một nửa', 'ly cuối trước 6 tiếng', 'Tập sau: trân châu từ củ gì?'; DSN-A07 đạt. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ thử bằng SVG (canh.py): phin ly dùng chung một hàm ở 7 cảnh (có lớp giọt rơi và khói bốc), chìa khoá vàng/nâu và ổ khoá dùng chung, người ngồi bàn ba dáng (tỉnh, ngáp, gục ngủ), đầu nghiêng có pin, đồng hồ, cân, chuối, chổi, giường, trà sữa và củ. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Không logo, không thương hiệu; phin nhôm và ly thuỷ tinh vẽ chung kiểu Việt Nam; người vẽ đơn giản không nhận dạng; Khỉ là linh vật kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Mỗi khung có chuyển động riêng: giọt cà phê rơi và khói bốc (S01-01, S01-04), đòn cân lắc (S01-02), tia tỉnh nhấp nháy và đầu bạn ngáp lắc (S01-03), phong bì bay (S02-01), kim đồng hồ quay và chìa hiện dần (S02-02), chìa lao vào ổ (S02-03), z bay lên (S02-04), hai chìa nhún so le (S03-01), chìa nâu lao vào và chìa vàng lơ lửng (S03-02/03), biển cấm rung (S03-04), kim đồng hồ quay và z bay (S04-01, khung dài nhất 5,1 s), chổi quét (S04-02), chìa nâu rơi (S04-03), kim quay (S05-01), mũi tên chạy (S05-02, khoảng 5,5 s + 0,6 s giữ). |
| DSN-C11 | Nhịp | Khung mở đầu cho thấy đúng vấn đề và chuyển động ngay từ khung 0 | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 (S01-01-a, ảnh bìa) là cận cảnh vấn đề: ly cà phê đen có phin chiếm khoảng 45% chiều cao khung và 40% chiều rộng, giọt cà phê rơi liên tục, khói bốc và camera tiến 8% ngay từ khung 0 (không chỉ chấm nhấp nháy). Chữ móc '2 calo' 2 từ cỡ 120 px, ở y 12–21,5% (1/3 trên vùng an toàn), không lộ đáp án. Nhãn loạt 'Đời thường kỳ lạ #6' chỉ hiện ở S01-04 (khoảng 8,4 s). 10 giây đầu đổi hình 4 lần: 0 s ly phin, 3,3 s cân chuối, 5,1 s hai người, 8,4 s dấu hỏi; chưa có sơ đồ trừu tượng nào trước 10,9 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: cùng một ly phin cà phê ở S01-01, S01-04, S03-04 (cùng hàm, cùng tỉ lệ); chìa vàng = adenosine, chìa nâu = caffeine giữ nguyên màu và hình ở mọi cảnh não S02-02 → S04-03; hàng 4 ổ khoá cùng vị trí; S03-02 → S03-03 cùng cảnh nhưng đổi bằng camera lùi và nhãn mới vì cùng một nhân quả; khoảng thời gian đi trái → phải ở S05-02 (ngày → đêm). |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-04-a:tham-hoi, S04-01-a:ngac-nhien, S05-02-a:vui-mung) và có mặt ở cảnh kết S05-05-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
