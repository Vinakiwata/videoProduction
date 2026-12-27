# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** huou-cao-co-7-dot-reels
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-27T22:21:05+07:00 · **Chốt:** 2026-12-27T22:21:06+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:b4e86f6e2e8e` |
| `01_script/script.yaml` | `974fc5ee7461badc` |
| `00_brief/brief.yaml` | `fe80a9ae0eab5310` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 15 đoạn kịch bản đều được phủ kín bởi 15 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 15 khung, 19 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 16 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 16 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 3 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 15 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Đã xem storyboard.png (15 khung) và bản vẽ thật 13 cảnh ở 300–540 px: mỗi khung một focal là cảnh toàn khung. S01-01 (ảnh bìa) là hươu cao cổ đứng nghiêng trên đồng cỏ, bảy đốt cổ vàng sáng dọc giữa cổ; nhãn '7 đốt, bằng cổ bạn?' và 'Động vật kỳ lạ #23' hiện từ khung 0; Khỉ thắc mắc góc phải dưới cạnh chân trước. Hươu đã vẽ lại sau khi chủ dự án chê 'quá xấu' (27/12/2026): thân–cổ–đầu một khối liền, lưng dốc, chân mảnh có gối, bộ lông lưới nâu–kem như thật. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời: S01-02 người 1,65 m đứng cạnh chân hươu 5 m, cổ cả hai có đốt vàng ('số đốt chỉ bằng cổ bạn… cổ dài nhờ đâu'); S02-01 bảng phấn đầu–cổ người với bảy đốt nhỏ; S02-02 một đốt cổ hươu cạnh thước kẻ ('gần bằng cây thước kẻ'); S02-03 bảy ô nhỏ và bảy thanh dài ('không thêm đốt… mỗi đốt dài ra'); S03-01 bốn thẻ chuột, người, hươu, cá voi đều số 7, con lười và lợn biển có dấu hỏi; S03-02 chuỗi gen nối tới cổ, tim, bàn tay ('lo nhiều việc khác'); S03-03 ổ khoá số 7 trên cột đốt sống; S04-01 bộ xương cổ trên hươu mờ, đốt lưng đầu tiên vàng; S04-02 hươu vươn tới tán keo cao, vòng cung tầm với; S04-03 hươu dạng chân cúi uống nước; S05-01 người cúi đầu sờ gáy, cục xương lồi sáng; S05-03 con mèo với bong bóng lời nói. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 3 SFX có lý do: pop khung 0 (bảy đốt sáng), pop khi nhãn tập sau hiện, pop khi nút THEO DÕI hiện; mật độ ≤ 2 mỗi 10 s. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Theo style kênh và luật kín khung: mọi khung là cảnh tràn bốn mép (đồng cỏ có mây, chim sát mép trên, đá và khóm cỏ sát mép dưới; lớp học và bàn học có kệ sách sát mép trên, đồ vật sát mép dưới; phòng ngủ tối). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là nhãn ngắn ≤ 5 từ: '7 đốt, bằng cổ bạn?', 'cổ dài nhờ đâu?', 'cổ bạn: 7 đốt nhỏ', '1 đốt dài như thước kẻ', 'không thêm đốt', 'gần như đều 7', '1 gen, nhiều việc', 'số 7 bị khoá', 'đốt cổ thứ 8?', 'với xa thêm 50 phân', 'dạng chân uống nước', 'sờ đốt cổ thứ 7', 'Tập sau: mèo kêu meo'; bỏ ký tự '≈' (không chắc có trong font); DSN-A07 đạt sau khi cho hai nhãn dài xuống 60 px hai dòng. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Asset vẽ được bằng SVG và đã vẽ thử: hươu cao cổ ba dáng (đứng, vươn, dạng chân uống nước) dùng chung một hàm, đốt sống cổ, thước kẻ, chuỗi gen, ổ khoá, biểu tượng chuột, cá voi, con lười, lợn biển, người nhìn nghiêng, con mèo. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Không logo, không thương hiệu; người vẽ nghiêng không nhận dạng; Khỉ là linh vật kênh; không hình y khoa gây sợ ở phần dị tật (chỉ ổ khoá số 7). |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Khung dài khoảng 5 s (S02-02, S03-01, S04-02) có chuyển động riêng: thước kẻ trượt, xương nhún; thẻ thú nhún, ngoại lệ nhấp nháy; vòng tầm với nhấp nháy, tán cây rung, đuôi vẫy. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: bảy đốt vàng trên cổ hươu (S01-01, S01-02) lặp lại ở cổ người (S02-01) và hai hàng so sánh (S02-03), khép vòng ở 'đốt cổ thứ bảy của bạn' (S05-01); cùng một con hươu (một hàm vẽ) ở bốn cảnh đồng cỏ; lớp học cho các sơ đồ. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 2 lần (S04-01-a:ngac-nhien, S05-01-a:vui-mung) và có mặt ở cảnh kết S05-04-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
