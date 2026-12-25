# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** khi-dit-do
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-25T14:52:45+07:00 · **Chốt:** 2026-12-25T14:53:05+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:ca1195f54970` |
| `01_script/script.yaml` | `bdcc618a7d49d4d7` |
| `00_brief/brief.yaml` | `8ec35c97648eb94c` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 16 đoạn kịch bản đều được phủ kín bởi 19 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 19 khung, 19 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 20 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 20 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 4 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 19 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Đã xem storyboard.png (19 khung): mỗi khung một focal là cảnh toàn khung; S01-01 (ảnh bìa) là khỉ ngồi trên cành nhìn từ sau với mông đỏ rực, nhãn 'mông đỏ để làm gì?' và 'Động vật kỳ lạ #22' hiện sẵn từ khung 0, Khỉ thắc mắc góc phải dưới vùng an toàn; màn kết logo ở focal e1. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời: S01-02 khỉ đực đỏ dần + lịch lật đúng 'tới mùa ghép đôi, nó lại đỏ đậm hơn'; S01-03 cận mắt khỉ đúng 'đôi mắt của những con khỉ khác'; S02-01 bầy khỉ trên vách Cát Bà đúng 'có cả ở Việt Nam'; S02-02/S02-03-a mặt cắt da với mạch máu đúng 'mạch máu', 'màu của máu'; S02-03-b mạch phồng đúng 'máu dồn về'; S03-01/S03-02-a hai ảnh mặt đực; S03-02-b cắt ở 'Ngoài tự nhiên' (span 0,4) sang bãi rừng; S03-03 khỉ cái ửng đỏ; S04-01/02 người áo đỏ, áo xanh, khỉ chộp chuối; S04-03 mắt khỉ và mắt người; S05-03 hươu 7 đốt; S05-04 màn kết. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 4 SFX có lý do: whoosh nhẹ khung 0 (không im lặng mở đầu); click khi nhãn 'đỏ đậm hay nhạt?' hiện (ảnh thí nghiệm); pop khi nhãn tập sau hiện; pop khi nút THEO DÕI hiện. Mật độ ≤ 2 mỗi 10 s. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Theo style kênh và luật kín khung: mọi khung là cảnh tràn bốn mép (rừng núi đá vôi, vách đá bên biển, khu nghiên cứu trong rừng, lối mòn, đồng cỏ, góc học tập); mặt cắt da đặt trên nền rừng chứ không trên nền phẳng. Màu cảnh đã lọc chỉ còn màu trong scene_palette + palette (DSN lint SẠCH). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là nhãn ngắn ≤ 4 từ: 'mông đỏ để làm gì?', 'mùa ghép đôi: đỏ hơn', 'ai đang nhìn?', 'da trần, không lông', 'nhiều mạch máu', 'màu của máu', 'máu dồn về', 'đỏ đậm hay nhạt?', 'nhìn lâu hơn', 'đỏ hơn: được chú ý', 'khỉ cái cũng đỏ', 'né áo đỏ', 'lấy của áo xanh', 'giả thuyết', 'mắt đọc màu da?', 'màu máu để khoe', 'Tập sau: cổ hươu'. Cỡ 64–80 px, trên tấm nền; DSN-A07 đạt sau khi chỉnh span S03-02 và rút nhãn S04-03-a. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Asset vẽ được bằng SVG: cành cây, vách đá, khỉ hoạt hình (thân nâu vàng, mặt và mông hồng đỏ), mặt cắt da có mạch máu, khung ảnh gỗ, khay trái cây và chuối, người áo đỏ/áo xanh dạng phẳng, cận mắt, hươu cao cổ có đốt cổ sáng, góc học tập. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Không logo hay nhân vật bản quyền; người trong cảnh là hình phẳng không nhận dạng; Khỉ là linh vật của kênh; khỉ vẽ tế nhị, không cảnh nhạy cảm (mông chỉ là vùng da đỏ, nhìn từ sau khi ngồi). |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Khung dài nhất S03-01 (4,6 s), S04-02 (4,4 s), S02-01 (4,2 s) sẽ có chuyển động riêng khai ở 06 (khỉ cái quay đầu nhìn, khỉ đực chạy vòng chộp chuối, khoanh sáng lần lượt trên bầy khỉ); không khung nào > 5 s; S02-03 và S04-03 đã tách hai khung. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: A-KHI-CANH dùng ở móc và chốt S05 (khép vòng); A-MAT-CAT-DA giữ qua S02-02 và S02-03-a rồi đổi sang A-MACH-PHONG cùng góc nhìn; A-HAI-ANH giữ qua S03-01 và S03-02-a; A-AO-DO và A-GIAT-CHUOI cùng lối mòn; A-HAI-MAT qua hai khung S04-03. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 2 lần (S04-01-a:ngac-nhien, S05-01-a:vui-mung) và có mặt ở cảnh kết S05-04-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
