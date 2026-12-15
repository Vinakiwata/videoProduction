# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** gau-bac-cuc
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-15T12:37:26+07:00 · **Chốt:** 2026-12-15T12:37:28+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:478c625fd180` |
| `01_script/script.yaml` | `d84e613bb21c42f7` |
| `00_brief/brief.yaml` | `5e5bd07c007aaca7` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 16 đoạn kịch bản đều được phủ kín bởi 16 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 16 khung, 18 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 16 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 16 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 8 tiếng động, dày nhất 4 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 16 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 13 SVG thật + 4 PNG linh vật (/tmp/gb/c1–c2.png), 16 khung, mỗi khung một điểm nhìn chính: gấu to + sợi lông trong suốt (móc), da đen lộ ra, dấu hỏi + Khỉ, gấu xanh ở vườn thú + Khỉ, ống hút ánh sáng, tia bị chặn, đá bào, bọt xà phòng, ánh sáng hắt tung, sợi lông đầy bọt khí, gấu trắng (lùi máy), tảo trong lông, gấu đi + Khỉ, khoảng ngắt, wombat, màn kết. Sửa khi tự soát: đỉnh băng che đầu gấu (dời sang trái), màu đen ngoài bảng cảnh, màu tảo trong sơ đồ đổi sang màu nhận diện. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: lông rỗng trong suốt, khí trong lông làm trắng (SRC1, SRC2); da đen (SRC4); gấu xanh do tảo ở nơi ấm (SRC3, SRC4); giả thuyết dẫn sáng và đo bác bỏ (SRC5, SRC6). Đá bào, bọt xà phòng minh hoạ cùng hiện tượng. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | SFX gắn hành động: whoosh nhẹ khung 0; pop 'da màu đen'; pop Khỉ thắc mắc; pop Khỉ ngạc nhiên ở gấu xanh; click 'sai!'; pop 'như đống đá bào'; pop Khỉ vui; click nút THEO DÕI. Khoảng ngắt 1 s không có tiếng động. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: mọi gấu dùng chung bear() theo bản duyệt 15/12; mọi sợi lông dùng chung hair(); cảnh băng chung arctic(); sơ đồ ≤ 4 màu; tối đa 2 sơ đồ liền nhau (S02-02/03, S03-03/S04-01). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá ≤ 4 từ: khung 0 'lông không trắng!' 80 px; còn lại 72 px, nhãn loạt 48 px; không '=' hay '→'; mọi chữ có tấm nền, trong vùng an toàn. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động: gấu nhấp nhô/bước, sợi lông nảy, tuyết rơi, lông vén đập, dấu hỏi nhảy, cây rung, tia sáng chạy, dấu X đập, mảnh đá văng, bọt nảy, tia hắt chạy, chấm tảo nhấp nhô, wombat lắc, khối vuông nảy; S04-02 lùi máy từ sợi lông ra con gấu. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Thiết kế gốc: gấu, vườn thú, bếp, wombat, sơ đồ đều tự vẽ; linh vật của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính (~50 s), 16 khung, đổi hình mỗi 2–5 s; bằng chứng hình ở khung 0; câu hỏi chính ~4 s; khoảng ngắt 1 s trước teaser. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: gấu luôn quay phải trên cùng nền băng; khung chốt gấu đi trên băng với Khỉ vui, quay lại câu móc; khoảng ngắt giữ cùng cảnh rồi mới chuyển sang teaser. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-03-a:tham-hoi, S02-01-a:ngac-nhien, S05-01-a:vui-mung) và có mặt ở cảnh kết S05-04-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
