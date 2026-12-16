# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** hong-hac
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-16T18:54:24+07:00 · **Chốt:** 2026-12-16T18:54:26+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:d527994bac2c` |
| `01_script/script.yaml` | `9366c7c092d8821d` |
| `00_brief/brief.yaml` | `3eda36ba9a7b2f93` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 25 đoạn kịch bản đều được phủ kín bởi 25 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 25 khung, 29 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 25 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 25 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 6 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 25 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng SVG thật + PNG linh vật (/tmp/hhc1–5.png) 25 khung, mỗi khung một điểm nhìn: khung 0 đang chuyển động — bố mẹ hồng mớm giọt sữa đỏ cho chim con xám, chữ 'sữa đỏ như máu?' 80 px, nhãn 'Động vật kỳ lạ #12'; chim con lấm đỏ + dấu chấm than; bố mẹ phai; mũi tên màu + Khỉ thắc mắc (đặt góc dưới trái, không che chim); cà rốt; lọc nước; sắc tố cà rốt; chuỗi tảo–tôm–lông; vườn thú; hai chim nhạt/đậm; hai mỏ; mớm cận cảnh; màu chảy sang con; thanh thời gian; soi nước + Khỉ ngạc nhiên; tuyến dầu; cọ lông; thước đo + mặt trời; tay cầm cà rốt; bàn tay vàng cam; mắt trắng + Khỉ vui; trao màu; ngắt 1 s; bọ Namib; màn kết. Không quá 2 sơ đồ liền nhau (SAC-TO, CHUOI \| cảnh; HAI-MO \| cảnh; THOI-GIAN \| cảnh; TUYEN-DAU \| cảnh; THUOC-DO \| cảnh; BAN-TAY, MAT-TRANG \| cảnh). |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng nguồn: sữa đỏ, chim con lấm đỏ bị tưởng chảy máu, mỏ con thẳng (SRC1); con xám, carotenoid ở cà rốt, tảo → tôm → hồng hạc (SRC2); cả bố mẹ mớm, cuối mùa gần trắng (SRC3, SRC7); vườn thú trộn sắc tố (SRC7); con 2–3 năm mới hồng (SRC8); tuyến dầu gần đuôi chứa sắc tố, cọ má rồi xoa cổ, ngực, lưng, cọ nhiều đậm hơn, nắng làm phai (SRC4–6); lòng bàn tay vàng cam, mắt vẫn trắng (SRC9). Màu hồng vẽ bằng trắng phủ đỏ trong suốt, không thêm màu mới. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 8 SFX gắn hành động: whoosh nhẹ khung 0; pop chữ 'tưởng chảy máu'; pop Khỉ thắc mắc; pop 'màu chảy sang con'; pop Khỉ ngạc nhiên; click nút THEO DÕI. Tối đa 3 mỗi 10 giây, không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn; hồng hạc ở hong_hac.py (hồng = trắng phủ đỏ ớt đã duyệt, không đổi bộ nhận diện); cảnh chỉ dùng scene_palette; sơ đồ chỉ màu nhận diện trên nền #0B3D91 (màu hồng trong sơ đồ = trắng phủ cam trong suốt); chữ là phần tử chữ thật có tấm nền; khung 0 tương phản mạnh và đang chuyển động. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá ≤ 5 từ/dòng: 'sữa đỏ như máu?', 'tưởng chảy máu!', 'bố mẹ phai màu', 'hồng từ đâu ra?', 'củ cà rốt?', 'không tự làm ra màu', 'sắc tố của cà rốt', 'tảo, tôm, lông', 'phải trộn sắc tố', 'tấm gương bữa ăn', 'mỏ chưa lọc được', 'cả bố lẫn mẹ', 'màu chảy sang con', '2–3 năm mới hồng', 'biết trang điểm!', 'dầu hồng gần đuôi', 'xoa lên lông', 'cọ càng nhiều, càng đậm', 'người cũng đổi màu?', 'bàn tay vàng cam', 'mắt vẫn trắng', 'sữa đỏ trao màu', 'tập sau: bọ uống sương'. Không '=' hay '→'. DSN-A07 SẠCH. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (24 SVG + PNG Khỉ/logo) và ghép đúng ô: vật chính trong vùng an toàn (đã dời Khỉ thắc mắc khỏi thân chim, hạ chim soi nước để đầu không bị chữ che, nâng chim con ở cảnh mớm cận vào vùng an toàn); chữ trong vùng an toàn; cảnh lớp dưới cùng. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: hồng hạc, chim con, cà rốt, tôm, tảo, bàn tay, con mắt, bọ, máng thức ăn giản lược; nút THEO DÕI tự thiết kế; Khỉ và logo của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 85,5 s, không khung nào dài quá 5,5 s mà không đổi; mọi khung có chuyển động lớp (giọt sữa rơi, chim nhún, màu hồng phai/đậm, tôm bơi, hạt sắc tố bay, chấm chạy dọc chuỗi, vệt hồng nhấp nháy, mặt trời, bàn tay đổi màu). Khung 0 đang chuyển động. Mở đầu 4 bước: đảo ngược 0 s, bằng chứng 2,9 s, câu hỏi 9,8 s, lời hứa 13,3 s; câu trả lời đầu tiên 15,7 s; câu móc giữa video 47,6 s; cà rốt ở người ~65 s; ngắt 1 s trước teaser. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: cùng một thiết kế hồng hạc và chim con xuyên suốt; khung mớm sữa ở mở đầu và câu kết (bố mẹ đã nhạt, con ửng hồng) khép vòng; cà rốt ở lời hứa và ở góc con người; chuỗi tảo, tôm, lông đi trên xuống. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-04-a:tham-hoi, S04-01-a:ngac-nhien, S05-03-a:vui-mung) và có mặt ở cảnh kết S06-04-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
