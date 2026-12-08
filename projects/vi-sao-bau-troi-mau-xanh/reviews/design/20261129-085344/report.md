# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** vi-sao-bau-troi-mau-xanh
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-11-29T08:53:44+07:00 · **Chốt:** 2026-11-29T08:54:12+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:752a6fb66cdf` |
| `01_script/script.yaml` | `50cbbbc4408e90a9` |
| `00_brief/brief.yaml` | `e26343beb491ebb8` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 14 đoạn kịch bản đều được phủ kín bởi 16 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 16 khung, 26 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 21 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên, minh hoạ ánh sáng dùng thêm 7 màu quang phổ). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 21 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 7 tiếng động, dày nhất 3 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 16 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png từng khung: mỗi khung một focal rõ — S01-00 câu hỏi 108 px vàng; S01-01 Mặt Trời trắng-vàng góc trên (lớn nhất, có tia); S02-01 lăng kính tách 7 màu chiếm 55% khung; S02-02 sóng xanh–tím (vào sau, tương phản); S03-01 đám phân tử phủ trời; S03-02 hình tán xạ giữa khung; S03-03-a tia xanh tung toé, b tia đỏ thẳng (vào sau, đỏ trên nền xanh đậm); S03-04 mũi tên xanh hội tụ về Khỉ; S04-01 hai cột so sánh; S04-02 tia hoàng hôn dài; S04-03-a chấm xanh rơi rụng; S04-03-b cảnh hoàng hôn; S05-01 hai ô ngày/chiều; S05-02 nút ĐĂNG KÝ (focal e1, có pulse). |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Đối chiếu từng hình với lời: lăng kính tách ánh trắng thành dải đỏ→tím (S02-01 'ánh nắng gồm nhiều màu như cầu vồng'); sóng đỏ 2 chu kỳ vs xanh/tím 7–8 chu kỳ cùng chiều rộng (S02-02); phân tử bé so với sóng dài (S03-01 'nhỏ hơn bước sóng cả nghìn lần'); tán xạ: tia trắng vào phân tử, toả 12 mũi tên mọi hướng, 8 xanh dài + 4 đỏ/vàng ngắn — đã sửa để không gây hiểu sai rằng chỉ ánh xanh bị tán xạ (S03-02/03 'sóng càng ngắn càng bị tán xạ mạnh'); hai cột xanh cao/tím thấp + con mắt (S04-01, đúng hai lý do của RMG); Trái Đất cong, tia trưa ngắn thẳng đứng vs tia hoàng hôn dài xiên qua khí quyển dày, hội tụ tại người quan sát (S04-02); chấm xanh rơi rụng dọc tia còn lại cam đỏ (S04-03). Không có hình trái lời. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | SFX trong timeline dự kiến: whoosh nhẹ khung 0 (móc ảnh bìa — bài học video trước), pop khi dấu hỏi bật ở câu 'Màu xanh ấy từ đâu ra?', whoosh nhẹ khi tia sáng vào lăng kính, pop nhẹ khi chữ 'tán xạ' hiện (vế 'Hiện tượng này gọi là tán xạ', trước từ khoá ~0,3 giây nên không đè), pop khi 'Bầu trời xanh!' bật cùng Khỉ reo, whoosh nhẹ khi tia hoàng hôn vẽ dài, click khi nút ĐĂNG KÝ nảy. 7 SFX/~55 giây, mỗi cái gắn một phần tử (DSN-A09 đạt). |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn; cảnh thật (trời trưa trên đồng cỏ, hoàng hôn trên biển) bằng màu tự nhiên scene_palette; khung giải thích nền xanh đậm #0B3D91; mọi chữ trên tấm nền xanh đậm (text_plate always); minh hoạ ánh sáng dùng bảng màu quang phổ (chủ dự án duyệt 29/11/2026, spectrum: true); Khỉ PNG gốc ở 3 điểm nhấn + logo ở cảnh kết; màn kết giống video trước (logo, 'Cảm ơn bạn đã xem!', nút ĐĂNG KÝ, nhãn AI 30 px sát mép dưới). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá/nhãn, không chép lời: 'Màu xanh từ đâu ra?', 'Nhiều màu như cầu vồng', 'sóng dài'/'sóng ngắn', 'phân tử khí', 'tán xạ', 'Xanh tán xạ mạnh hơn', 'Đỏ đi thẳng', 'Bầu trời xanh!', 'Sao trời không tím?', 'Nắng ít tím hơn xanh', 'Mắt nhạy màu xanh', 'Đường đi dài hơn', 'Còn lại đỏ cam', 'Ngày xanh / Chiều đỏ cam' — đều ≤ 5 từ, rút gọn ý chính của câu tương ứng. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset là hình phẳng vẽ được bằng SVG (sóng sin là path, lăng kính là polygon + dải màu, mũi tên, chấm tròn, cột, cung tròn Trái Đất, ô biểu tượng, cảnh phong cảnh nhiều lớp); chuyển động thuộc bộ có sẵn của Tool 07: draw (tia, sóng, mũi tên), pop/scale_in/fade, loop flow/bob/pulse/shimmer/rotate/wiggle, camera zoom_in/zoom_out, chuyển cảnh cut/crossfade/zoom_through (DSN-A01 schema đạt). Khỉ và logo là PNG có sẵn. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình tự thiết kế: lăng kính và cầu vồng là hiện tượng vật lý chung (không phỏng bìa album hay logo nào), nút ĐĂNG KÝ tự vẽ không dùng logo YouTube, linh vật Khỉ là của kênh. Không nhân vật hay tác phẩm có bản quyền. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Nhịp thị giác theo mốc ước: thay đổi có nghĩa mỗi 1–3 giây — S01-01 (4,1 giây) có 4 lượt vào ở 0/0,3/0,6/2,1/2,5 giây; S02-01 lăng kính vẽ 1,2 giây rồi đổi khung ở 3,2 giây; S03-03 tách 2 khung (2,0 + 3,0 giây); S04-01 (5,0 giây — dài nhất) có lượt vào ở 0/0,25/1,5/1,75/2,75 giây nên không đoạn nào tĩnh quá 2,3 giây; S04-03 tách 2 khung. Không khung tĩnh > 5 giây. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: A-TROI-DONG-CO dùng chung cho ảnh bìa, S01-01, S03-01 (zoom vào trời), S03-04/05 (thu ra) — cùng một cánh đồng; A-PHAN-TU giữ cùng hộp qua S03-03-a/b; A-SONG-DO dùng lại ở S03-01 (so với phân tử); sơ đồ khí quyển giữ nguyên hộp từ S04-02 sang S04-03-a; hướng ánh sáng nhất quán từ trên trái xuống (tia nắng S01-01, tán xạ, tia xanh/đỏ S03-03), hoàng hôn từ trái; Khỉ thắc mắc ở ảnh bìa và S01-01 cùng góc phải. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-01-a:tham-hoi, S03-04-a:vui-mung, S04-01-a:ngac-nhien) và có mặt ở cảnh kết S05-02-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Khung cuối S05-02-a/e5 có nhãn AI "Giọng đọc tạo bằng AI" 30 px, sát mép dưới (đáy 98.6% chiều cao), hiện khoảng 3.3 giây (ước; timeline kiểm lại bằng mốc thật). |
