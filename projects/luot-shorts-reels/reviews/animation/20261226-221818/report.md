# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** luot-shorts-reels
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-26T22:18:18+07:00 · **Chốt:** 2026-12-26T22:18:19+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:cdf7be6d2289` |
| `02_design/storyboard.yaml` | `3326eef5ed7616c6` |
| `05_timeline/timeline.yaml` | `7c4729aa34ed38c0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 21 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 17 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 2 màu/hình (≤ 4); 16 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 16 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 45 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 0 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard 21 asset = assets.yaml 21 mục: 16 cảnh SVG (canh.py), nút THEO DÕI, 4 PNG linh vật chép từ kho kênh (logo màn kết bản Reels là logo Khỉ Khám Phá (logo_khi_kham_pha.png)). Ghép đủ 18 khung bằng hình thật theo toạ độ storyboard (/tmp/sx_ghep.png). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem tờ ghép 18 khung. Sửa theo góp ý chủ dự án 26/12/2026 (bàn tay vẽ xấu, chim bị lìa cổ): bàn tay vẽ lại lần ba (chủ dự án 26/12/2026 tối: 'chưa đúng, rất gớm') theo số đo thật quy theo máy rộng 7 cm — mỗi phần là một khối viền cong liền (Catmull-Rom), không còn nét ống tròn hay khối bong bóng: lòng bàn tay sau máy, lộ gót tay dưới đáy và cạnh ngón út bên phải; cổ tay 5,8 cm hẹp hơn bàn tay 8,4 cm; gò ngón cái phủ góc dưới-trái máy liền với gót tay, có đường chỉ tay; ngón cái hai đốt 3,0 + 2,5 cm, thuôn 2,2 → 1,8 cm, gập 11° ở khớp, đầu ngón hơi dẹt, móng 1,15 × 0,95 cm cách đầu ngón 0,22 cm, hai nếp khớp mặt lưng, bóng ngón đổ lên màn hình; bốn ngón ôm sau máy chỉ lộ gờ 0,3–0,46 cm qua mép phải (trỏ 1,65, giữa 1,75, áp út 1,6, út 1,35 cm), có khe giữa ngón; bóng máy đổ lên gót tay; tay áo ở cổ tay; chim bồ câu vẽ lại thành một khối liền thân, cổ, đầu (cổ phủ chồng lên thân và đầu, vệt óng ánh nằm trong lòng cổ) và chuyển động áp cho cả con chim nên cổ không tách khỏi thân ở bất kỳ khung nào; đã soi cỡ thật 1080 px cả 5 cảnh có tay và hai đầu cú gập ngón cái (±7°): gốc ngón luôn dính liền gò tay; 6 cảnh vượt 16 màu (17) nên bỏ màu lẻ (mũi mèo, lọ trên kệ, gáy sách). Khung đầu: phòng ngủ tối, điện thoại có ba cột ô quay với khung vàng ngang như máy đánh bạc, ngón cái đặt trên màn hình; Khỉ thắc mắc góc phải dưới chỉ chạm mép tay; chữ và nhãn loạt nằm trên vùng cửa sổ và tường. Chim bồ câu, bộ đếm 10 / 3 / ?, máng hạt trống có dấu gạch, máy đánh bạc không chữ thương hiệu. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động có chu kỳ khác nhau: ba cột ô quay trôi lên 1,1/0,9/1,3 s, ngón cái gập quanh khớp gốc ±7° (công thức swing mới, thay cho trôi dọc làm gốc ngón rời bàn tay) 0,9 s, đèn viền nhấp nháy 0,6 s (PHONG-NGU); ô chán mờ dần 2 s, ô sao lấp lánh 0,7 s; chim ló ra gật gù 0,9 s (cả con chim, 6 px dọc, 10 px ngang), quầng đèn bàn sáng nhịp 1,4 s, tờ ghi chép trên bàn nhích 1,8 s (thêm sau khi QC đo đoạn tĩnh 6,6–11,3 s ở cảnh hộp chim); mổ nút 0,7 s (cả con chim nhào tới 10 px) với vòng sáng ở nút và hạt rơi; chim nghỉ thở 2,2 s; số trên bộ đếm cuộn 1,8 s, chim mổ nhanh 0,38 s (cả con chim); hết hạt vẫn mổ 0,5 s; ô quay máy đánh bạc 0,55–0,85 s, cần gạt 1,2 s, đèn 0,5 s; hơi cơm bay 1,8 s; vùng não loé 0,8 s, sao 0,6 s; cột video trôi 3 s; bảng tin chọn riêng trôi 3,4 s, tim nhấp nhô 1,4 s; phim não phải sáng nhịp 1 s; dải bảng tin chạy xuống mép 2,4 s, mũi tên 0,8 s; con trỏ nháy 0,8 s, ba ô gợi ý sáng lệch pha 1,2/1,5/1,8 s; lá màn kết 2,2 s. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung một chuyển động chính gắn với lời: S01-01 ô quay chạy, ngón cái vuốt ('kéo một chiếc máy đánh bạc'); S01-02 chán mờ, sao sáng; S02-01 chim mổ, hạt rơi; S02-02 chim nghỉ; S02-03 số nhảy, chim mổ nhanh ('không đoán được… gần như không nghỉ'); S02-04-a hết hạt vẫn mổ; S02-04-b ô quay và cần gạt; S03-01 não tối, chỉ hơi cơm bay; S03-02 vùng phần thưởng loé ('bùng lên'); S03-03 cột video trôi; S04-01-a bảng tin chọn riêng có tim; S04-01-b phim phải sáng; S04-02 dải bảng tin chạy mãi qua mép bàn; S05-01 về lại ô quay; S05-03 ô gợi ý sáng lần lượt. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Cảnh có khối bằng gradient trong brand + scene_palette (≤ 16 màu, ANI-A03 đạt); nút dùng màu nhận diện; dùng chung hàm: phòng ngủ phong_ngu(), điện thoại và bàn tay dien_thoai(), ô hình thu nhỏ thumb(), chim bồ câu chim(), mặt cắt hộp hop_cat(), não nao(), phim lat_cat(). |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là SVG vector, viewBox 540×960 cho cảnh toàn khung; nút 520×185 cho ô 40%×8%; linh vật PNG 512 px hiện ở 216 px; chữ số trên bộ đếm dùng font Be Vietnam Pro. |
