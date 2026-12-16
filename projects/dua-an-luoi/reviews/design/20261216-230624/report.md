# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** dua-an-luoi
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-16T23:06:24+07:00 · **Chốt:** 2026-12-16T23:06:26+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:ed9df2c9e871` |
| `01_script/script.yaml` | `db9e393de80b4694` |
| `00_brief/brief.yaml` | `19086ca26c2fa2f6` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 19 đoạn kịch bản đều được phủ kín bởi 19 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 19 khung, 20 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 19 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 19 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 8 tiếng động, dày nhất 3 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 19 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng SVG thật + PNG linh vật (/tmp/dua2_khung_1–3.png, /tmp/dua2_fix.png) 19 khung, mỗi khung một điểm nhìn: khung 0 lưỡi + miếng dứa + kéo enzim + chấm rát, máy quay phóng dần, chữ 'dứa ăn lại lưỡi bạn?' 80 px, nhãn 'Vị giác kỳ lạ #4'; so sánh tươi/hộp; dấu hỏi + Khỉ thắc mắc; đĩa dứa tích; kính lúp lớp nhầy (vào bằng zoom_through từ lưỡi), lưới sợi đạm (máy quay phóng tiếp); kéo enzim bay xuống lưới; lưới thủng tế bào đỏ + Khỉ ngạc nhiên; thịt bò qua kính lúp thấy bó sợi đạm; ướp dứa, kính lúp thấy kéo cắt đứt bó sợi; nồi đun; kéo duỗi thành sợi trong lửa; lưỡi hồng + lon dứa + tích; chảo nướng; lưới dệt lại + Khỉ vui; lưỡi + dứa khép vòng; ngắt 1 s; chuối; màn kết. Không có sơ đồ trừu tượng: mọi cơ chế đặt trong kính lúp trên chính vật thật. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng nguồn: lớp nhầy là đạm, bromelain cắt (SRC1); thịt là sợi đạm, dứa tươi làm mềm, dứa hộp không (SRC4), ướp lâu nhão (SRC5); nhiệt khi đóng hộp (SRC2); nướng/luộc (SRC3); lưỡi tự lành (SRC10); nhiệt làm enzim mất cấu trúc (SRC11, vẽ kéo duỗi thành sợi). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 8 SFX gắn hành động: whoosh nhẹ khung 0; pop so sánh; pop Khỉ thắc mắc; click lưới thủng; pop Khỉ ngạc nhiên; pop ướp dứa; pop chảo nướng; click nút THEO DÕI. Tối đa 3 mỗi 10 giây, không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style mới: phẳng có khối (gradient giữa màu đã duyệt, đổ sáng), nét tròn; lưỡi, dứa, kéo, lưới dùng chung hàm; chỉ scene_palette; chữ là phần tử chữ thật có tấm nền; khung 0 tương phản và đang chuyển động. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá ≤ 5 từ/dòng: 'dứa ăn lại lưỡi bạn?', 'tươi rát, hộp không', 'vì sao?', 'ăn không rát', 'tấm áo mưa', 'dệt từ sợi đạm', 'enzim cắt đạm', 'áo thủng, lưỡi rát', 'thịt cũng là sợi đạm', 'ướp dứa, thịt mềm', 'dứa hộp đã nấu', 'nóng làm kéo hỏng', 'hộp: vô hại', 'nướng qua là hết rát', 'lưỡi tự lành', 'dứa ăn bạn thật!', 'tập sau: quả ra hiệu'. Không '=' hay '→'. DSN-A07 SẠCH. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (16 SVG + PNG Khỉ/logo) và ghép đúng ô: vật chính trong vùng an toàn (đã hạ kính lúp thịt để chữ không che, nới khe bó sợi bị cắt cho thấy rõ); Khỉ ở góc dưới trái không che kính lúp; chữ trong vùng an toàn; cảnh lớp dưới cùng. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: lưỡi, dứa, lon không nhãn hiệu, miếng thịt bò, nồi, chảo, kính lúp, kéo enzim, chuối; nút THEO DÕI tự thiết kế; Khỉ và logo của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 71,3 s, khung dài nhất ~7 s (S05-02 kéo duỗi) có lửa nhấp nháy và kính lúp nhún; mọi khung có chuyển động lớp; máy quay zoom_in ở khung 0 và hai khung kính lúp đầu. Mở đầu 4 bước: đảo ngược 0 s, bằng chứng 2,9 s, câu hỏi 8,4 s, lời hứa 11,6 s; câu trả lời đầu tiên 13,3 s; ngắt 1 s trước teaser. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục một mạch: lưỡi ở khung 0 → zoom_through vào kính lúp trên cùng chiếc lưỡi → cùng lưới sợi đạm và kéo enzim xuyên suốt (lưỡi, thịt, nhiệt, lưỡi lành) → câu kết quay lại đúng cảnh lưỡi khung 0; cùng thiết kế miếng dứa, lon, thịt. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-03-a:tham-hoi, S03-02-a:ngac-nhien, S06-02-a:vui-mung) và có mặt ở cảnh kết S06-06-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
