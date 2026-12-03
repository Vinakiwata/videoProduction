# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** mat-troi-cua-qua-khu
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-01T10:51:19+07:00 · **Chốt:** 2026-12-01T10:51:20+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:580a6cf01955` |
| `02_design/storyboard.yaml` | `83b093eaa4f60a20` |
| `05_timeline/timeline.yaml` | `b0559f711c7916df` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 33 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 28 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 8 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 14 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 92 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 18 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 5 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 33 asset ở 53 chỗ (31 khung). assets.yaml đủ 33 mục (animation sync): 28 SVG vẽ bằng _src/ve_hinh.py và canh.py (8 cảnh: ảnh bìa, đồi chiều, vũ trụ, vũ trụ khi Mặt Trời tắt, bàn tay, núi có phòng thí nghiệm, hoàng hôn, trời đêm; 20 sơ đồ/lớp phủ/icon/nút), 5 PNG linh vật chép từ kênh (thắc mắc, ngạc nhiên, thích lắm, vui, logo). 25 asset có chuyển động theo lớp: quầng nắng, mây trôi, tia nắng, sao nhấp nháy, chuỗi chấm sáng/neutrino chạy dọc đường, mưa hạt qua bàn tay, hạt ma xuyên núi và quả cầu lóe, sóng gợn lan, quỹ đạo có chấm chạy, hai tín hiệu 2017 chạy song song, lõi nhấp nháy, chấm zíc zắc, người chen giữa đám đông, chấm đi lòng vòng, chấm trượt trục thời gian, kim đồng hồ quay ngược, tia khúc xạ, mặt biển lấp lánh, tay chỉ trời. Ảnh bìa tĩnh (đúng luật khung 0). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (33 hình, hai nền nâu và xanh) và ghép thử cả 31 khung bằng hình thật theo box storyboard, có tấm nền chữ và khung vùng an toàn (/tmp/sx_ghep.png). Lớp phủ trùng toạ độ cảnh vũ trụ 540×960 nên chuỗi sáng nối đúng mép Mặt Trời tới Trái Đất, quỹ đạo đi qua Trái Đất, sóng lan từ tâm Mặt Trời; đường zíc zắc và tia neutrino nằm đúng trong mặt cắt; vòng Mặt Trời thật nằm ngay dưới Mặt Trời nhìn thấy, dưới chân trời; Khỉ ở ảnh bìa không che gì, ở S04-07 không che hai cột và nhãn; đồng hồ S01-02 ở trời trống bên trái, không đè đầu bạn nhỏ; ngón tay rút ngắn cho đúng tỉ lệ, vòng vàng khoanh đúng móng ngón trỏ. Bạn nhỏ dùng chung figure() đẹp (mắt đốm sáng, má hồng, tóc hai búi, viền da) ở 4 cảnh, bản quay lưng ở hoàng hôn. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chủ yếu fade của nhãn) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, draw ease_in_out, scale_in/slide/drop/grow/wipe ease_out; vòng bob/pulse/shimmer sine_in_out; không chuyển động tuyến tính cứng ngoài chấm chạy dọc đường (along) và kim xoay (rotate) — vốn là chuyển động đều. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa: kim đồng hồ quay ngược (Mặt Trời của quá khứ); chấm sáng chạy từ Mặt Trời xuống Trái Đất (ánh sáng cần thời gian); chuỗi sáng vẫn chạy khi Mặt Trời đã tắt (vẫn sáng 8 phút); chấm chạy dọc quỹ đạo (vẫn quay); sóng gợn lan cùng nhịp chuỗi sáng (lực hút cùng tốc độ); hai tín hiệu chạy song song chạm đích cùng lúc (LIGO 2017); lõi nhấp nháy; chấm vàng đi lòng vòng trong zíc zắc và chen giữa đám đông (vì sao lâu); chấm đi thẳng so với chấm lòng vòng; chấm trượt dài trên trục thời gian (rất lâu); hạt neutrino chạy thẳng ra trong khi chấm sáng còn kẹt; mưa hạt xuyên bàn tay; hạt ma xuyên núi vào quả cầu lóe; chấm chạy dọc tia khúc xạ cong, Mặt Trời nhìn thấy dập dềnh lên xuống (nâng hình lên) — thêm sau khi render lint bắt khung S05-03 ít chuyển động 4,9 s; mặt biển lấp lánh; tay chỉ trời. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, không gradient (quầng sáng là các vòng tròn đục dần), nét tròn ở mũi tên, kim, tia, đường đi. Hình lặp lại dùng chung hàm: sun_disc()/glow() cho mọi Mặt Trời, sun_section() cho mọi mặt cắt, earth() cho Trái Đất, stars() cho bầu trời sao, random_walk() cho hai đường lòng vòng, cloud(), hills(), figure()/head()/face() cho bạn nhỏ, figure_back() cho bản quay lưng, bubble() cho bong bóng. Icon/sơ đồ ≤ 4 màu nhận diện (ANI-A03 đạt); cảnh 4–14 màu trong scene_colors. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 28 SVG vector thuần (ANI-A02 đạt), mỗi SVG cắt theo viewBox. Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 5 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất rộng 26% × 1080 = 281 px ≤ 512 px; logo màn kết 540 px ≤ 1024 px (ANI-A07 đạt). |
