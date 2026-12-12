# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** ca-map-greenland
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-12T22:01:15+07:00 · **Chốt:** 2026-12-12T22:01:16+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:dc86ec2caada` |
| `01_script/script.yaml` | `9adee03f1396703d` |
| `00_brief/brief.yaml` | `15afec2988a83114` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 17 đoạn kịch bản đều được phủ kín bởi 17 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 17 khung, 19 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 19 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 19 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 7 tiếng động, dày nhất 3 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 17 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 15 SVG thật + 3 PNG linh vật (/tmp/gl/c1–c2.png) đủ 17 khung, mỗi khung một điểm nhìn chính: cá mập lớn dưới băng (móc), đồng hồ cát, giấy khai sinh trống + Khỉ, vòng gỗ/đốt sống, đốt sống trơn gạch chéo, thước 1 cm, bóng cá mập chấm sáng ở mắt, cận mắt, mặt cắt thuỷ tinh thể, hạt cacbon vào mắt, đường cacbon vọt sau 1955, 28 cá mập 3 con cam + Khỉ, mũi tên tính ngược, cá mập và thước 5 m, cá mập dưới băng + Khỉ, chim bay, màn kết. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: tuổi và cỡ (SRC1), đốt sống mềm không vòng (SRC2, SRC3), lớn <½ inch/năm (SRC3), lõi thuỷ tinh thể hình thành trước khi sinh (SRC3, SRC4), giữ cacbon nước biển (SRC2), 3/28 con nhỏ nhất mang dấu thử bom (SRC3); biểu đồ chỉ là đường cacbon, không vẽ vụ nổ. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 5 SFX gắn hành động: whoosh khung móc; pop chữ 150 tuổi; pop Khỉ thắc mắc S02-01; whoosh đẩy vào mắt S03-02; pop Khỉ ngạc nhiên S04-04 và S05-02; click nút THEO DÕI. Không quá 5 trong 10 giây. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: mọi cá mập dùng chung hàm shark() theo bản chủ dự án duyệt 12/12; nền biển băng dùng chung arctic(); sơ đồ ≤ 4 màu; xen kẽ sơ đồ và cảnh, tối đa 2 sơ đồ liền nhau (S02-02, S02-03). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá ≤ 5 từ: khung 0 'sinh trước vua Quang Trung?' 80 px; còn lại 72 px, nhãn loạt và '1955' 48 px; không '=' hay '→'; mọi chữ có tấm nền, trong vùng an toàn (DSN-A05/A07/A08 đạt). |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ và ghép đúng ô; chuyển động: cá mập nhấp nhô, hạt nước nhấp nháy, cát chảy, giấy trôi, vạch thước nhích, chấm sáng mắt đập, hạt cacbon trôi, lõi mắt nhấp nháy, tia sáng chạy, đỉnh đồ thị nảy, 3 con cam nhấp nháy, cánh chim vỗ. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Thiết kế gốc: cá mập, băng, đồng hồ cát, giấy, thước, người lặn, chim, sơ đồ đều tự vẽ; linh vật của kênh; không người thật, thương hiệu hay cảnh bạo lực. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 4,58 âm tiết/giây (tổng ~73 s), 17 khung, đổi hình mỗi 3–6 s; bằng chứng hình ở khung 0 (cá mập lớn); câu hỏi chính ~6 s; tên cơ chế 'thuỷ tinh thể' ở khung S04-01 sau nửa video. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một con cá mập theo một hướng (quay phải) trong cùng biển băng; khung chốt S05-02 quay lại cảnh khung 0 với Khỉ ngạc nhiên, khép vòng câu móc; mạch nhân quả trên xuống. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S02-01-a:tham-hoi, S04-04-a:ngac-nhien, S05-02-a:ngac-nhien) và có mặt ở cảnh kết S05-04-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
