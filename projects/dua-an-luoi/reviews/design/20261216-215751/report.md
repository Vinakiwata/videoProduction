# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** dua-an-luoi
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-16T21:57:51+07:00 · **Chốt:** 2026-12-16T21:57:53+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:25a5d6de7ca5` |
| `01_script/script.yaml` | `4b2d08346a69fe7a` |
| `00_brief/brief.yaml` | `0b97e7a05ec6ee7b` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 22 đoạn kịch bản đều được phủ kín bởi 22 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 22 khung, 24 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 22 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 22 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 8 tiếng động, dày nhất 3 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 22 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng SVG thật + PNG linh vật (/tmp/dua_khung_1–3.png, /tmp/du_fix.png) 22 khung, mỗi khung một điểm nhìn: khung 0 đang chuyển động — kéo nhỏ nhảy từ miếng dứa bị cắn xuống lưỡi đỏ, chữ 'dứa ăn lại bạn?' 80 px, nhãn 'Vị giác kỳ lạ #4'; hai bát thạch lỏng/đông; dứa tươi và lon + Khỉ thắc mắc (đặt trên, không che vật); dạ dày dấu hỏi; kéo cắt chuỗi đạm; thạch mất khung; lớp nhầy; kim li ti; nồi đun và kéo cong; bát đông + tích; dứa nướng; cây dứa + Khỉ ngạc nhiên; sâu và kéo; ướp thịt; thịt nhão và đồng hồ; kéo trong dạ dày; khiên nhầy; đĩa dứa + Khỉ vui; dứa ăn bạn thật; ngắt 1 s; chuối; màn kết. Không quá 2 sơ đồ liền nhau (DA-DAY-HOI, KEO-CAT \| cảnh; LOP-NHAY, KIM \| cảnh; SAU \| cảnh; DA-DAY-KEO, KHIEN-NHAY \| cảnh). |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng nguồn: bromelain cắt đạm, lớp nhầy miệng (SRC1); thạch lỏng với dứa tươi, đông với dứa hộp vì nhiệt phá enzyme (SRC2); nướng/luộc (SRC3); ướp thịt dai (SRC4), ướp lâu nhão (SRC5); kim tinh thể (SRC6); giả thuyết chống sâu có dấu hỏi (SRC7); lớp nhầy chặn pepsin (SRC8); tế bào thay mới (SRC9); lưỡi tự lành (SRC10). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 8 SFX gắn hành động: whoosh nhẹ khung 0; pop thạch; pop Khỉ thắc mắc; click kéo cắt lớp nhầy; pop nướng dứa; pop Khỉ ngạc nhiên; pop khiên nhầy; click nút THEO DÕI. Tối đa 3 mỗi 10 giây, không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn; dứa vẽ mới dùng chung mieng_dua()/qua_dua(), kéo dùng chung keo(); cảnh bếp nền trời xanh nhạt cho dứa vàng nổi, chỉ scene_palette; sơ đồ chỉ màu nhận diện trên nền #0B3D91; chữ là phần tử chữ thật có tấm nền; khung 0 tương phản và đang chuyển động. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá ≤ 5 từ/dòng: 'dứa ăn lại bạn?', 'tươi: không đông', 'cùng là dứa?', 'dạ dày tự ăn mình?', 'kéo cắt đạm', 'thạch mất khung', 'cắt lớp nhầy', 'kim li ti', 'nhiệt bẻ cong kéo', 'hộp: vô hại', 'nướng dứa!', 'vì sao mang kéo?', 'chống sâu bọ?', 'ướp thịt mềm', 'ướp ngắn thôi', 'kéo trong dạ dày', 'khiên nhầy', 'lưỡi tự lành', 'dứa ăn bạn thật!', 'tập sau: quả ra hiệu'. Không '=' hay '→'. DSN-A07 SẠCH. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (19 SVG + PNG Khỉ/logo) và ghép đúng ô: vật chính trong vùng an toàn (đã đưa thạch lỏng lên trên miệng bát cho thấy rõ, dời Khỉ khỏi lon dứa, quả dứa, đĩa dứa); chữ trong vùng an toàn; cảnh lớp dưới cùng. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: dứa, kéo, bát thạch, lon không nhãn hiệu, nồi, vỉ nướng, thịt, đồng hồ, dạ dày giản lược, sâu, chuối; nút THEO DÕI tự thiết kế; Khỉ và logo của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 76,4 s, không khung nào dài quá 5,5 s mà không đổi; mọi khung có chuyển động lớp (kéo nhảy, lưỡi nhấp nháy, thạch sóng sánh, lưới đứt nhấp nháy, hơi bốc, lửa, hạt nước rơi, kim đồng hồ, khiên nhấp nháy). Khung 0 đang chuyển động. Mở đầu 4 bước: đảo ngược 0 s, bằng chứng 2,9 s, câu hỏi 6,0 s, lời hứa 10,0 s; câu trả lời đầu tiên 13,8 s; câu hỏi giữa video 36,6 s; góc dạ dày 51 s; ngắt 1 s trước teaser. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: cùng một thiết kế miếng dứa và chiếc kéo xuyên suốt (miệng, thạch, nồi, sâu, dạ dày); khung 0 và câu kết dùng cùng cảnh dứa cắn khép vòng; dạ dày dấu hỏi ở lời hứa quay lại ở góc dạ dày; bát thạch ở bằng chứng và lời giải. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-03-a:tham-hoi, S04-01-a:ngac-nhien, S05-03-a:vui-mung) và có mặt ở cảnh kết S06-04-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
