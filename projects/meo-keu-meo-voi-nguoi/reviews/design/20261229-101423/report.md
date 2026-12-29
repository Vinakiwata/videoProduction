# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** meo-keu-meo-voi-nguoi
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-29T10:14:23+07:00 · **Chốt:** 2026-12-29T10:14:24+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

22 mục: 22 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:41f0908a1808` |
| `01_script/script.yaml` | `4ca5cac64951a000` |
| `00_brief/brief.yaml` | `407613e83a56d1b0` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 21 đoạn kịch bản đều được phủ kín bởi 21 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 21 khung, 25 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 22 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 22 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 5 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 21 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Đã xem storyboard.png (21 khung) và tờ ghép bằng hình thật (20 cảnh SVG, meo_khung.png ở 540 px): mỗi khung một focal là cảnh toàn khung. S01-01 hai mèo lớn trên bờ tường chiếm gần hết bề ngang; S01-03 mèo cam dựng đuôi ngửa đầu kêu trước cửa có chân người; S03-02 ba dải nhịp xếp trên–dưới; S04-03 hai cánh cửa chủ nam/nữ; S05-03 ba vòng sáng ở bát, cửa, chân người. Không khung nào có hơn 2 thứ tranh chú ý. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời và nguồn: S01-01 hai mèo miệng ngậm ('gần như không kêu meo với nhau'); S01-02 trái hai mèo dựng đuôi, phải mèo trắng lông dựng khè ('dựng đuôi chào… gừ, khè'); S01-03 cửa mở, chân người, mèo chạy ra kêu; S01-04 mèo hoang lặng trên mái; S02-01 bốn mèo con kêu; S02-02 mèo con lạc ngoài giỏ kêu, mẹ quay đầu lại; S02-03 ba dáng lớn dần, bong bóng nhỏ dần rồi chỉ còn vòng trống; S03-01 tay người đưa vào; S03-02 ba nhịp cơm, cửa, vuốt ve; S03-03 mèo con–mẹ và mèo lớn–người cùng dáng; S04-01 nét sóng cao màu cam trong sóng gừ trầm; S04-02 sóng mèo cạnh sóng em bé khóc gần trùng, ba người nhíu mày; S04-03 bốn bong bóng quanh chủ nam, hai quanh chủ nữ (nam 4,3 · nữ 1,8); S04-04 chủ mải điện thoại, mèo che màn hình; S05-01 dấu tích ở mèo nhà, dấu hỏi ở mèo lạ; S05-03 bát, cửa, chân người lần lượt sáng; S05-05 quạ nhìn người đội mũ. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 5 SFX có lý do: pop khung 0 cùng hai mèo và chữ móc; pop khi mèo kêu 'meo!' ở cửa (S01-03); pop ở nhịp 'kêu là được việc' (S03-02); pop khi nhãn tập sau hiện; pop khi nút THEO DÕI hiện; ≤ 2 mỗi 10 s; không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Theo style kênh và luật kín khung: mọi khung tràn bốn mép (dây cờ, kệ sách hoặc tủ bếp sát mép trên; sỏi, thước kẻ, gạch sàn hoặc thảm sát mép dưới); chữ trên tấm nền xanh đậm; Khỉ 3 lần; màn kết có logo + nút. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là nhãn ngắn ≤ 5 từ lấy từ on_screen_text của kịch bản (đổi 'trừ khi có người' thành 'khi có người' cho đủ thời gian đọc 2,0 s); DSN-A07 đạt. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ thử bằng SVG: một hàm mèo chung (meo.py: ngồi, kêu, nằm, mèo con; đuôi cuộn hoặc dựng; lông dựng khi khè; 3 bộ lông) dùng ở 18 cảnh; bong bóng, giỏ mây, ống chân người, tay người, người đứng nam/nữ, bát, sóng âm, đầu đeo tai nghe, quạ là hàm dùng chung. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Không logo, không thương hiệu; mèo, người, quạ vẽ chung không nhận dạng; Khỉ là linh vật kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Mỗi khung có chuyển động riêng: đuôi vẫy và đầu nghiêng (S01-01), đuôi dựng rung và đầu khè giật (S01-02), cửa lắc và bong bóng (S01-03), đuôi và đèn (S01-04), dấu hỏi nảy (S01-05), bong bóng 'mi!' lần lượt (S02-01), mẹ quay đầu (S02-02), bong bóng nhỏ dần (S02-03), tay đưa vào (S03-01), ba nhịp sáng lần lượt (S03-02), hai bong bóng (S03-03), nét cam nhấp nháy (S04-01), hai nét sóng (S04-02), bong bóng bật theo nhịp nhanh ở chủ nam, chậm ở chủ nữ (S04-03), ba bong bóng to dần (S04-04), dấu tích và dấu hỏi (S05-01), mèo con mờ dần (S05-02), ba vòng sáng lần lượt (S05-03, giữ 1 s), mắt quạ và đường nhìn chạy (S05-05). |
| DSN-C11 | Nhịp | Khung mở đầu cho thấy đúng vấn đề và chuyển động ngay từ khung 0 | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 (S01-01-a, ảnh bìa) là đúng vấn đề: hai mèo lớn đối mặt trên bờ tường, mỗi con cao khoảng 30% khung, cả cặp chiếm khoảng 90% bề ngang; đuôi vẫy ±16°, đầu nghiêng và camera tiến 8% ngay từ khung 0. Chữ móc 'không kêu meo?' cỡ 96 px ở y 12–26% (1/3 trên vùng an toàn), không lộ đáp án. Nhãn loạt 'Động vật kỳ lạ #24' chỉ hiện ở S01-05 (khoảng 11 s). 10 giây đầu đổi hình 4 lần: 0 s hai mèo, 3,1 s đuôi/khè, 5,6 s mở cửa, 8,3 s mèo hoang; không sơ đồ trừu tượng. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: con mèo nhà là cùng một mướp cam ở mọi khung có người (S01-03 → S05-03); mèo con cam là bản nhỏ của nó; bếp dùng chung một nền; sóng gừ có nét cam ở S04-01 và S04-02 cùng kiểu; S05-03 → S05-04 giữ khung. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-05-a:tham-hoi, S04-01-a:ngac-nhien, S05-03-a:vui-mung) và có mặt ở cảnh kết S05-06-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
