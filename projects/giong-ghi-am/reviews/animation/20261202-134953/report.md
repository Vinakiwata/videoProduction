# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** giong-ghi-am
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-02T13:49:53+07:00 · **Chốt:** 2026-12-02T13:49:55+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:0974de931fa6` |
| `02_design/storyboard.yaml` | `693a1f5884c209d2` |
| `05_timeline/timeline.yaml` | `1c3fa7920668f020` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 31 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 26 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 7 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 15 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 72 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 12 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 5 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 31 asset ở 41 chỗ (27 khung). assets.yaml đủ 31 mục (animation sync): 26 SVG vẽ bằng _src/ve_hinh.py và canh.py (7 cảnh: ảnh bìa, phòng ngủ nghe điện thoại, phòng thu, công viên nhóm bạn, bịt tai, phòng chấm giọng, phòng ngủ mỉm cười; 19 sơ đồ/lớp phủ/icon/nút), 5 PNG linh vật chép từ kênh. 24 asset có chuyển động theo lớp: gợn sóng chạy ra từ điện thoại, micro, miệng; đường không khí và đường xương có gợn sóng chạy dọc; xương sọ, vòng rung, phần trầm cộng thêm, phần trầm bị mất, tiếng vang thùng phuy, đèn ON AIR nhấp nháy; núm vặn quay ngược; mũi tên dB nhấp nhô; cơ tí hon co giãn; sóng giọng trôi ngang; cuộn băng quay; đoạn rung nhấp nháy dưới kính lúp; nốt nhạc, tim, mây dập dềnh. Ảnh bìa tĩnh (đúng luật khung 0). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (31 hình, hai nền) và ghép thử cả 27 khung bằng hình thật theo box storyboard, có tấm nền chữ và khung vùng an toàn (/tmp/sx_ghep.png). Lớp phủ phòng ngủ dùng chung KID_X/KID_TOP/KID_S của canh.py nên sóng mảnh bật ra đúng điện thoại (345, 459) và thùng phuy bao đúng đầu (230, 454); đường không khí và đường xương dùng chung viewBox 600×700 với mặt cắt đầu nên đi đúng từ miệng vào tai, từ dây thanh lên ốc tai; giọng cài lén tô đúng hàng thứ ba trên màn hình; nhãn trầm/cao và BASS nằm đúng dưới cột, dưới núm. Tai giữa đã vẽ lại to hơn (ba xương con rõ, cơ tí hon là khối cam riêng, ốc tai trong kính lúp). Đường gợn sóng (data-flow) để trống cỡ nên gợn sóng lấy đúng motion.size (22 px cảnh, 24–26 px mặt cắt đầu, cách nhau 52–64 px cho thoáng) — bản đầu ghi data-flow="1" khiến gợn chỉ rộng 1 px, đã sửa và xem lại trên khung chụp. Bạn nhỏ dùng chung figure() đẹp (mắt đốm sáng, má hồng, tóc có kiểu, viền da), thêm tư thế giơ điện thoại và hai tay bịt tai. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chủ yếu fade của nhãn) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, draw ease_in_out, scale_in/wipe ease_out; vòng bob/pulse sine_in_out; không chuyển động tuyến tính cứng ngoài núm vặn quay, cuộn băng quay và gợn sóng chạy dọc đường — vốn là chuyển động đều. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa (sau bản render đầu, RND-A04 bắt khung mặt cắt đầu đứng 4,3 s: đã làm gợn sóng hai đường to hơn 48–54 px, tai và dây thanh nhấp nháy; mức trắng thanh dB nhấp nhô, mũi tên nhảy 28 px; gợn sóng cảnh hiện rõ; bạn nhỏ, nhóm bạn dập dềnh rõ hơn; tim bay vừa nhấp nhô vừa nhấp nháy): gợn sóng từ điện thoại (nghe lại ghi âm); sóng nhọn nhấp nháy (cao, mỏng); gợn sóng từ micro, đèn ON AIR (trên sóng phát thanh); dấu tích nhấp nhô (ghi đúng); gợn sóng trắng đi vòng ngoài vào tai và vòng cam đi trong xương, xương sọ đậm lên và vòng rung vàng quanh dây thanh, ốc tai nhấp nháy (hai con đường); phần trầm cam nhấp nháy trên cột (xương cộng thêm); phần mất nét đứt nhấp nháy (micro mất phần trầm); núm vặn quay ngược, sóng loa yếu dần (vặn nhỏ âm trầm); gợn sóng từ miệng sang hai bạn (người khác nghe qua không khí); vòng rung quanh đầu bịt tai; tiếng vang trong thùng phuy; mũi tên dB lên/xuống; cơ tí hon co giãn; sóng trầm trôi chậm, sóng mảnh trôi nhanh, tia chớp (bất ngờ); dấu hỏi nhảy cạnh giọng của chính mình; cột tự chấm nhấp nhô; đoạn rung dưới kính lúp (lộ sự hồi hộp); tim bay (đã quen). |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, không gradient, nét tròn ở sóng, mũi tên, đường. Hình lặp lại dùng chung hàm: bedroom(), kid() cùng toạ độ cho 4 cảnh phòng ngủ; figure()/head()/face() cho mọi bạn nhỏ; flow() cho mọi đường gợn sóng (RIP dùng chung tham số); sine()/spiky() cho mọi dạng sóng; spiral() cho ốc tai; bars()/head_icon()/mic_icon() cho hai sơ đồ cột; meter() cho hai thanh dB; tape()/reel() cho băng ghi âm; bubble(), star(), cloud(). Icon/sơ đồ ≤ 4 màu nhận diện (ANI-A03 đạt sau khi bỏ màu nền thẻ thứ năm ở A-SONG-RUN); cảnh trong scene_colors. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 26 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 5 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất rộng 26% × 1080 = 281 px ≤ 512 px; logo màn kết 540 px ≤ 1024 px (ANI-A07 đạt). |
