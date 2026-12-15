# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** ot-cay-ao-giac
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-15T21:30:33+07:00 · **Chốt:** 2026-12-15T21:30:35+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:97b4723dfd6f` |
| `01_script/script.yaml` | `157ed4e9eea00c50` |
| `00_brief/brief.yaml` | `22af51d5610efcce` |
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
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng SVG thật + PNG linh vật (/tmp/ot/c1.png, c2.png, comp.png) cả 19 khung, mỗi khung một điểm nhìn: khung 0 ớt đỏ to + lửa ảo trên nền xanh đêm, chữ 'ớt không hề nóng!' 80 px, nhãn 'Vị giác kỳ lạ #1'; chim ngậm ớt; não có dấu hỏi + Khỉ thắc mắc; lưỡi có công tắc; chìa khoá giả bật công tắc lên não; huy chương; hai đĩa ớt với chuột và chim; chim gieo hạt; khiên ớt chặn chuột + Khỉ ngạc nhiên; địa cầu chấm ớt; tàu lượn (2 khung, Khỉ vui ở khung 2); giọt dầu trên lưỡi; cốc sữa; ớt bốc khói; ngắt 1 s; tỏi; màn kết. Không quá 2 sơ đồ liền nhau (S02-01/S02-02; S04-01 và S05-01 đứng riêng). |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng nguồn: công tắc báo nóng = TRPV1 bật ở nhiệt độ gây bỏng, chất cay bật nó (SRC1 Nobel 2021); chuột tránh ớt cay, ăn ớt không cay, chim ăn cả hai, chim thải hạt nảy mầm (SRC2, SRC3); hơn 2 tỷ người lớn thích cái bỏng (SRC4); sữa giảm cay, chất cay ưa dầu (SRC5, SRC6). Ớt xanh ở đĩa phải là quy ước 'không cay', chữ nói rõ. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 7 SFX gắn hành động: whoosh nhẹ khung 0; pop chữ chim; pop Khỉ thắc mắc; click chìa khoá bật công tắc; pop Khỉ ngạc nhiên; pop Khỉ vui; pop uống sữa; click nút THEO DÕI. Tối đa 3 mỗi 10 giây, không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn; quả ớt theo bản duyệt 15/12 (ot.py); cảnh chỉ dùng scene_palette (thêm đỏ ớt đã duyệt); sơ đồ chỉ màu nhận diện trên nền #0B3D91; chữ là phần tử chữ thật có tấm nền; khung 0 tương phản mạnh. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá ≤ 5 từ/dòng: 'ớt không hề nóng!', 'chim không thấy cay!', 'lừa não?', 'công tắc báo nóng', 'chìa khoá giả!', 'Nobel 2021', 'chuột hay chim?', 'chuột né, chim ăn', 'chim gieo hạt', 'vị cay là vũ khí!', 'hơn 2 tỷ người', 'tưởng nguy, mà an toàn', 'mê cái bẫy', 'nước không ăn thua', 'uống sữa!', 'lửa ảo!', 'vũ khí giấu kín'. Không '=' hay '→'. DSN-A07 SẠCH. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (16 SVG + PNG Khỉ/logo) và ghép đúng ô: vật chính trong vùng an toàn; Khỉ ở góc phải không che vật chính; chữ trong vùng an toàn; cảnh lớp dưới cùng. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: ớt, chim, chuột, đĩa, tàu lượn, cốc sữa, tỏi giản lược; huy chương chung chung không logo, không chữ; nút THEO DÕI tự thiết kế; Khỉ và logo của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 67 s, không khung nào dài quá 5 s mà không đổi; mọi khung có chuyển động lớp (lửa bập bùng, chim nhún, công tắc chớp, chìa khoá trượt, hạt rơi, khiên nhấp nháy, toa tàu lao, sóng nước trôi, giọt đỏ trôi, khói bốc). Câu hỏi chính ~6 s; tiến hoá sau ~30%, con người ~55%, mẹo 1/3 cuối; ngắt 1 s trước teaser. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: quả ớt cùng một thiết kế ở khung 0, não, khiên, khói (khung cuối vòng về khung 0: lửa thành khói); hai đĩa giữ nguyên qua S03-01 → S03-02; tàu lượn giữ qua S04-02 → S04-03; cảnh ớt bốc khói giữ nguyên qua khoảng ngắt. Nhân quả trên xuống: chìa khoá → công tắc → não. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-03-a:tham-hoi, S03-04-a:ngac-nhien, S04-03-a:vui-mung) và có mặt ở cảnh kết S05-06-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
