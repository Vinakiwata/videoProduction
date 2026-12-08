# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-11-30T13:17:13+07:00 · **Chốt:** 2026-11-30T13:17:15+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:e514b75b7839` |
| `02_design/storyboard.yaml` | `267fb8033001f7ee` |
| `05_timeline/timeline.yaml` | `92ce861f663331dc` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 35 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 30 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 4 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 13 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 68 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 14 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 5 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 35 asset ở 63 chỗ (24 khung). assets.yaml đủ 35 mục, hiệu tập hợp mã bằng rỗng: 30 SVG vẽ bằng _src/ve_hinh.py và canh.py, 5 PNG linh vật chép từ kênh (thắc mắc, ngạc nhiên, thích lắm, vui, logo). 21 asset có chuyển động theo lớp: biển (mây trôi, sóng, vệt nắng), mặt cắt dưới nước (bọt, tia sáng, gợn mặt nước), cửa sông (sóng), cốc nước (bọt), tàu hàng và thân tàu (dập dềnh), lưới máy bay (vệt sáng), dấu hỏi, ổ khoá, khoang không khí lấp lánh, khoang ngập và bọt, mũi tên dạt nước, lực đẩy và hai lực nhấp nháy, đĩa cân, sóng khối nước, lưới bể bơi, mép nước vạch tải trọng, tàu chúi (bọt khí ở mũi dập dềnh — thay dải nước mờ chữ nhật trông như khối lạ khi xem tờ khung 07), chậu nước, tim bình luận. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (35 hình, hai nền nâu và xanh) và ghép thử cả 24 khung bằng hình thật theo box storyboard, có tấm nền chữ và khung vùng an toàn (/tmp/sx_ghep.png).<br>- Ảnh bìa: dải xanh đậm viền vàng chữ 'TÀU 200.000 TẤN / SAO KHÔNG / CHÌM?!', tàu hàng nổi trên mặt biển, cây đinh chìm dưới nước có bọt và mũi tên vàng; Khỉ và logo đặt chỗ trống.<br>- Lưới máy bay: 500 máy bay nhỏ tách rời từng chiếc (thu nhỏ 1,45 → 1,2 sau khi soi khung render cỡ thật thấy các máy bay chồng nhau thành cột).<br>- Tàu hàng: thân xanh đậm, cabin trắng, chồng container cam/vàng, đường nước khớp mặt biển 56 % của A-BIEN và A-CUA-SONG.<br>- Mặt cắt ngang thân tàu: đường nước nét đứt trùng mặt nước 34 % của A-BIEN-MAT-CAT; mũi tên dạt nước nằm đúng hai mạn (mạn ở x 190/590 trong viewBox 780×200 — mô tả storyboard ghi 160/620 là ước lượng ban đầu, hình đã tính lại từ toạ độ thân tàu); mũi tên lực đẩy chạm sát đáy; hai lực dài bằng nhau.<br>- Mặt cắt dọc (bí ẩn/khoang/ngập) cùng dáng, đường nước trùng mặt nước của cảnh. Mép nước A-MUC-NUOC dừng đúng vạch giữa vòng tròn tải trọng.<br>- Tàu 16 khoang: 4 khoang mũi xanh vẫn ngang; bản chúi 5 khoang ngập, có tảng băng.<br>- Chậu nước, viên giấy bạc, thuyền và ba đồng xu nằm đúng mặt nước và đáy chậu. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | 8 lượt vào của asset không ghi ease (fade nền cốc, cảnh, khoang ngập…); motion_defaults (chép từ hồ sơ đã duyệt của kênh, may-bay-400-tan) phủ hết: fade ease_out, pop back_out, drop ease_in, scale_in/slide ease_out; vòng bob/pulse/shimmer sine_in_out. Không có chuyển động tuyến tính cứng. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa: đinh rơi chìm; tàu trượt vào rồi dập dềnh (nổi); lưới máy bay bật (quy mô); dấu hỏi lắc trong thân tàu (bí mật); ổ khoá lắc (lời hứa); tàu hạ xuống, mũi tên dạt nước; lực đẩy mọc từ dưới lên; cân bật, đĩa dập dềnh; tàu hạ chậm cùng lực đẩy lớn dần → hai lực bằng nhau; khối nước + số bật; lưới bể bơi; khối thép rơi xuống đáy cạnh tàu nổi (hình dạng quyết định); khoang không khí lấp lánh (đáp án); nước dâng tới vạch tải trọng; tàu vào cửa sông; nước tràn khoang mũi, bọt thoát; tàu ngang chuyển sang chúi; giấy bạc chìm → thuyền nổi, đồng xu rơi vào; bình luận nảy. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, không gradient (nước sâu dần bằng các mảng phẳng chồng nhau), nét tròn ở mũi tên, dấu hỏi, ổ khoá, rong biển. Bóng đổ nhẹ #0B3D91 25% cho cốc, tàu hàng, mặt cắt dọc, cân, khối nước, tàu khoá, chậu, bình luận. Hình lặp lại dùng chung hàm: ship_side() cho tàu hàng ở ảnh bìa và A-TAU-HANG; section() cho ba mặt cắt dọc; liner() cho hai trạng thái tàu 16 khoang; arrow_v()/arrow_h() cho mọi mũi tên; cloud(), ripples() cho mọi cảnh. Icon/sơ đồ ≤ 4 màu nhận diện; cảnh ≤ 16 màu (ANI-A03 đạt). |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 30 SVG vector thuần (ANI-A02 đạt), mỗi file cắt theo viewBox để lớp chuyển động không tràn ô. Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 5 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất 26% × 1080 = 281 px ≤ 512 px; logo màn kết 540 px ≤ 1024 px (ANI-A07 đạt). Script đặt sys.dont_write_bytecode, không có __pycache__ trong 06_animation. |
