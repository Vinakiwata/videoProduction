# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** pin-sac-80
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-23T11:46:54+07:00 · **Chốt:** 2026-12-23T11:46:56+07:00

## Kết luận: ❌ KHÔNG ĐẠT — điểm chất lượng 96/100

21 mục: 20 đạt, 1 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## ❗ Phải sửa trước khi đi tiếp

### DSN-A07 · [Nghiêm trọng] Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc
- **Hiện trạng:** Chữ trên màn hình khó đọc:
- S04-02-b/e2: 4 từ hiện 1.3s, cần ≥ 2.2s
- **Cách sửa:** Xem hiện trạng, sửa sản phẩm rồi duyệt lại.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:11abf8e57dcf` |
| `01_script/script.yaml` | `12d9d53991d0883c` |
| `00_brief/brief.yaml` | `91026f214fedd1ed` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 16 đoạn kịch bản đều được phủ kín bởi 18 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 18 khung, 22 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 19 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ❌ Trượt | Chữ trên màn hình khó đọc:<br>- S04-02-b/e2: 4 từ hiện 1.3s, cần ≥ 2.2s |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 4 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 18 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Đã xem storyboard.png (18 khung): mỗi khung một focal; S01-01 (chữ ảnh bìa "cố tình chậm?" khớp tiêu đề đăng) là đoạn vạch pin cam 80–100% đang hiện ra chậm; S05-01 là vạch pin đầy; khung cảnh toàn khung lấy cảnh làm focal. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời: S01-01 vạch dừng ở 80% đúng 'cố tình sạc chậm lại khi tới tám mươi phần trăm'; S01-02 thỏ và ốc đúng 'nhanh… lê thê'; S02-01 hạt lithium chạy vào lớp than chì; S02-03 xe buýt chật; S03-01 tách ở 'Chặng một'; S03-02 ly nước rót chậm đúng phép so sánh; S04-02 tách ở 78% (đo theo giọng thật, đúng chữ 'gần sáng mới sạc nốt' (đêm → rạng sáng); S05-03 teaser ảnh đêm gộp nhiều tấm. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 4 SFX có lý do: whoosh khung 0 (không im lặng mở đầu); click khi nhãn '2 chặng sạc' hiện; pop khi nhãn tập sau hiện; pop khi nút THEO DÕI hiện. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Theo style kênh và luật kín khung mới: mọi khung là cảnh tràn bốn mép dùng scene_palette (≤ 16 màu) — đường chạy ngoài trời (A-THO-OC), phòng thí nghiệm (A-PIN-MO, A-PIN-NONG), bảng đen + bàn gỗ (A-BIEU-DO-1/2/3), phòng có kệ pin (A-HAO-MON), góc học tập (A-NEN-KET dưới màn kết); vạch pin dùng màu nhận diện; chữ trên tấm nền xanh đậm. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là nhãn ngắn ≤ 5 từ: 'cố tình chậm?', '20% cuối lê thê', 'gần đầy = chật', 'chặng 2: rót chậm', 'giữ 80% qua đêm'; không chép câu lời. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Asset vẽ được bằng SVG: điện thoại không logo, phòng thí nghiệm có kệ chai lọ, mặt cắt pin, kính lúp trên bàn, xe buýt chở hạt cam, bảng đen có biểu đồ hai đường, ly nước, phòng ngủ đêm/sáng, đường chạy có thỏ và ốc, góc học tập của Khỉ. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Không logo hay giao diện điện thoại thật; không nhân vật bản quyền; hạt lithium và Khỉ là thiết kế của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Khung dài nhất S02-01 4,6 s, S03-02 4,4 s, S01-02 4,2 s là cảnh có chuyển động riêng (hạt chạy, dòng điện chạy dọc đường cong, ốc bò) sẽ khai ở 06; S01-01 có vạch hiện dần 2,6 s; không khung > 5 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: A-SAC-PIN dùng ở móc và chốt (vạch 80% → vạch đầy) để khép vòng; A-PIN-MO giữ qua S01-03 và S02-01; ba biểu đồ cùng trục, chỉ đổi vùng tô sáng; phòng ngủ đêm → sáng giữ cùng bố cục. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 2 lần (S04-02-a:ngac-nhien, S05-01-a:vui-mung) và có mặt ở cảnh kết S05-04-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
