# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** bac-ha-lanh-ao-reels
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-26T16:34:53+07:00 · **Chốt:** 2026-12-26T16:34:54+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:dbd4d915827e` |
| `02_design/storyboard.yaml` | `a2ee33caac3d12d7` |
| `05_timeline/timeline.yaml` | `a959a25937a6eca9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 23 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 19 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 2 màu/hình (≤ 4); 18 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 16 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 47 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 0 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard 23 asset = assets.yaml 23 mục: 18 cảnh SVG (canh.py), nút THEO DÕI, 4 PNG linh vật chép từ kho kênh (logo màn kết bản Reels là logo Khỉ Khám Phá (logo_khi_kham_pha.png)). Ghép đủ 20 khung bằng hình thật theo toạ độ storyboard (/tmp/sx_ghep.png). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem tờ ghép 20 khung và soi cỡ thật các cảnh có người (bài học 26/12/2026 về bàn tay xấu, chim lìa cổ). Đã sửa trước khi duyệt: đầu người nhìn nghiêng lần đầu cằm dài, cổ mảnh nên vẽ lại sọ cân (cao ≈ rộng), cằm gọn, cổ ngắn, vai rộng; người chạy vẽ lại đúng tỉ lệ (đầu ≈ 1/7), đùi bằng cẳng chân, chân sau đạp đất, chân trước nâng gối, tay gập 90°, quần đùi theo đùi; người ngồi uống nước: hai chân (một duỗi, một co), lưng ngả, tay chống sau, chai kề miệng thay vì giơ trên đầu; NANG-KEO và NGAM-KEO 17 màu nên đổi bóng kẹo sang nâu, viền cổ áo sang xanh đậm sẵn có. Khung đầu: bếp ban ngày, viên kẹo sọc xanh to, nhiệt kế vạch đỏ ở mức ấm, hơi lạnh và bông tuyết bay lên; Khỉ thắc mắc góc phải dưới cạnh nhiệt kế. Cổng xanh trên màng vàng đọc rõ đóng/mở; phân tử menthol xanh lá có nhánh đỏ khác màu hẳn với cổng; huy chương chung không chữ. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động có chu kỳ khác nhau: hơi lạnh bốc 1,6 s, tuyết lấp lánh 0,9 s (BAN-KEO); gió lạnh trôi 1,2 s (NGAM-KEO); chuông rung 0,3 s, sóng âm 0,6 s, huy chương sáng 1,4 s; gió lạnh 1,4 s và chấm tín hiệu vàng chạy xuống dây thần kinh 0,9 s (CONG-LANH); phân tử bám nhún 0,9 s, phân tử trôi 1,8 s, hai dòng tín hiệu 0,7/0,8 s (MENTHOL); não run 0,18 s, tín hiệu chạy lên 0,7 s; lửa 0,8 s, tuyết 1,0 s, ớt và lá nhún 1,4/1,6 s; sâu bò 1,2 s; túi dầu lấp lánh 0,8 s; sâu lùi 0,5 s, kiến bỏ đi 0,6 s; kim nhích 18 px 1,4 s, vùng mát sáng nhịp 1,2 s, viên kẹo xoay một vòng 3 s, mây ngoài cửa sổ trôi 40 px 2,4 s, hơi lạnh trên viên kẹo 1,6 s (thêm sau khi QC đo đoạn tĩnh 4,3 s); quầng tuyết quanh cốc bùng 0,9 s; người chạy nhún 0,4 s, quầng mát 1,0 s, nắng 1,2 s; cột đỏ dâng nhịp 0,9 s; dấu gạch đập 0,9 s, hơi nóng bốc 1,4 s; gió mát 1,6 s; hơi trà bốc 22 px 1,2 s, quả hồng nhún 1,6 s, mây ngoài cửa sổ trôi 2,4 s (thêm sau khi QC đo đoạn tĩnh 4,0 s); lá màn kết 2,2 s. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung một chuyển động chính gắn với lời: S01-01 hơi lạnh bốc từ kẹo trong khi nhiệt kế đứng yên; S01-02 gió lạnh từ miệng; S01-03 chuông rung; S02-01 gió lạnh tới, cổng giữa mở, tín hiệu chạy; S02-02 menthol bám, cổng mở cả ba; S02-03 tín hiệu chạy lên não, não run; S02-04-a lửa và tuyết hai bên; S02-04-b chuông và huy chương sáng; S03-01 sâu bò tới lá; S03-02-a túi dầu lấp lánh; S03-02-b sâu lùi, kiến bỏ đi; S03-03 kim nhích ở vùng mát; S04-01 tuyết bùng quanh cốc; S04-02-a quầng mát quanh người chạy; S04-02-b cột đỏ dâng; S05-01-a dấu gạch trên kẹo; S05-01-b gió mát dưới bóng cây; S05-03 hơi trà. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Cảnh có khối bằng gradient trong brand + scene_palette (≤ 16 màu, ANI-A03 đạt); nút dùng màu nhận diện; dùng chung hàm: bếp bep(), lưỡi luoi(), cổng cong(), màng mang(), phân tử menthol(), kẹo keo(), nhiệt kế nhiet_ke(), lá la_bac_ha(), người dau_nghieng()/nguoi_chay()/nguoi_ngoi_uong(), công viên cong_vien(). |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là SVG vector, viewBox 540×960 cho cảnh toàn khung; nút 520×185 cho ô 40%×8%; linh vật PNG 512 px hiện ở 216 px. |
