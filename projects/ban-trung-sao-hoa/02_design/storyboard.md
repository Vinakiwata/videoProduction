# Storyboard — Hành tinh chạy 24 km/giây, sao tên lửa vẫn bắn trúng?

> Sinh tự động từ `storyboard.yaml` bằng `python -m vp design view`. Ảnh phác thảo: `storyboard.png`, `frames/`.

- **Bảng màu:** #0078E0, #FFC907, #FFFFFF, #5E270E, #FD8305, #669F2D, #0B3D91
- **Font:** Be Vietnam Pro / Be Vietnam Pro
- **Phong cách:** Minh hoạ phẳng (flat), nét tròn, bóng đổ nhẹ. Cảnh thật (kind scene) — hệ Mặt Trời nhìn từ trên có hành tinh quay thật, sơ đồ quỹ đạo cố định, bệ phóng tên lửa, trong xe khách, sân bóng, ăng ten chảo lúc chiều, bề mặt Sao Hỏa — bằng màu tự nhiên; người chỉ vẽ trong cảnh, kiểu hoạt hình dễ thương (mắt có đốm sáng, má hồng); đường bay, góc, số bí mật, thanh tốc độ, chữ, nút dùng bảng màu Khỉ Khám Phá; lớp phủ trùng toạ độ cảnh 540×960; khung giải thích nền xanh đậm

## Thư viện asset

| Mã | Loại | Mô tả | Màu |
|---|---|---|---|
| A-ANH-BIA | scene | Tranh ảnh bìa toàn khung: vũ trụ xanh đen có sao; Sao Hỏa lớn màu cam lao sang phải có vệt tốc độ trắng phía sau và vòng bia ngắm vàng trên mặt; tên lửa trắng sọc cam bay lên từ dưới trái theo đường chấm cong tới Sao Hỏa; dải trên có chữ vẽ trong hình bằng Be Vietnam Pro 800: '24 KM/GIÂY' vàng, 'SAO TÊN LỬA' trắng, 'VẪN BẮN TRÚNG?' trắng | #0A2A66, #145A9E, #1F7FC4, #4A98D6, #8AA6CF, #F2D49B, #E3BC78, #8A5A2B, #6B4A2E, #FF7A2F, #7CC36A, #5AA84C, #2F7A3A, #B4B4BC, #FFFFFF, #FFC907 |
| A-HE-MAT-TROI | scene | Hệ Mặt Trời nhìn từ trên, khung dọc: nền vũ trụ xanh đen có sao nhấp nháy; Mặt Trời vàng cam ở giữa có quầng sáng; hai quỹ đạo tròn mảnh (Trái Đất trong, Sao Hỏa ngoài); Trái Đất xanh và Sao Hỏa cam quay quanh Mặt Trời ngược chiều kim đồng hồ — Trái Đất quay nhanh hơn (lớp xoay quanh tâm Mặt Trời) | #0A2A66, #145A9E, #1F7FC4, #4A98D6, #8AA6CF, #F2D49B, #E3BC78, #8A5A2B, #6B4A2E, #FF7A2F, #7CC36A, #5AA84C, #2F7A3A, #B4B4BC, #FFFFFF, #FFC907 |
| A-HE-HOHMANN | scene | Như A-HE-MAT-TROI nhưng đứng yên để làm nền sơ đồ: Mặt Trời ở giữa, hai quỹ đạo, Trái Đất đứng ở bên trái quỹ đạo trong; sao nhấp nháy, quầng Mặt Trời nhấp nháy | #0A2A66, #145A9E, #1F7FC4, #4A98D6, #8AA6CF, #F2D49B, #E3BC78, #8A5A2B, #6B4A2E, #FF7A2F, #7CC36A, #5AA84C, #2F7A3A, #B4B4BC, #FFFFFF, #FFC907 |
| A-BE-PHONG | scene | Bệ phóng lúc bình minh: trời xanh chuyển vàng cam ở chân trời, biển xa, tháp phóng thép xám, tên lửa trắng sọc cam đứng thẳng, hơi lạnh trắng bốc quanh chân (lớp mây khói dập dềnh), mây trôi | #0A2A66, #145A9E, #1F7FC4, #4A98D6, #8AA6CF, #F2D49B, #E3BC78, #8A5A2B, #6B4A2E, #FF7A2F, #7CC36A, #5AA84C, #2F7A3A, #B4B4BC, #FFFFFF, #FFC907 |
| A-XE-KHACH | scene | Trong xe khách nhìn ngang: thành xe xanh, hai hàng ghế, cửa sổ lớn thấy cây xanh và cột điện lùi nhanh (lớp trôi ngang liên tục, bị cắt trong khung cửa); hai bạn nhỏ hoạt hình (áo cam tóc hai búi, áo xanh lá tóc ngắn) ngồi đối diện ném quả bóng cho nhau (lớp bóng nảy qua lại) | #0A2A66, #145A9E, #1F7FC4, #4A98D6, #8AA6CF, #F2D49B, #E3BC78, #8A5A2B, #6B4A2E, #FF7A2F, #7CC36A, #5AA84C, #2F7A3A, #B4B4BC, #FFFFFF, #FFC907 |
| A-SAN-BONG | scene | Sân bóng cỏ sọc xanh nhìn chéo: bạn nhỏ áo cam bên trái vừa chuyền bóng; bạn nhỏ áo xanh bên phải đang chạy (lớp dập dềnh); quả bóng trắng bay theo đường cong nét đứt tới dấu X vàng ở khoảng trống phía trước bạn đang chạy (chấm chạy dọc đường) | #0A2A66, #145A9E, #1F7FC4, #4A98D6, #8AA6CF, #F2D49B, #E3BC78, #8A5A2B, #6B4A2E, #FF7A2F, #7CC36A, #5AA84C, #2F7A3A, #B4B4BC, #FFFFFF, #FFC907 |
| A-ANG-TEN | scene | Ba ăng ten chảo khổng lồ màu trắng xám trên đồi lúc chiều, trời cam tím; sóng tín hiệu trắng đi lên trời từ ăng ten lớn nhất (gợn sóng chạy dọc đường) | #0A2A66, #145A9E, #1F7FC4, #4A98D6, #8AA6CF, #F2D49B, #E3BC78, #8A5A2B, #6B4A2E, #FF7A2F, #7CC36A, #5AA84C, #2F7A3A, #B4B4BC, #FFFFFF, #FFC907 |
| A-SAO-HOA-MAT | scene | Bề mặt Sao Hỏa: trời vàng cát nhạt, mặt đất cam nâu có đá; một hố lớn tròn ở giữa có vành nhô lên; tàu tự hành sáu bánh giản lược (thân trắng, cột camera) đứng bên trái vành hố; Mặt Trời nhỏ mờ; bụi bay nhẹ (lớp dập dềnh) | #0A2A66, #145A9E, #1F7FC4, #4A98D6, #8AA6CF, #F2D49B, #E3BC78, #8A5A2B, #6B4A2E, #FF7A2F, #7CC36A, #5AA84C, #2F7A3A, #B4B4BC, #FFFFFF, #FFC907 |
| A-SO-SANH-9-PHUT | diagram | Sơ đồ cao (viewBox 600×700): Trái Đất lớn xanh có mây trắng ở giữa; Sao Hỏa nhỏ cam có vệt tốc độ lướt ngang qua trước mặt Trái Đất từ trái sang phải (lớp trôi ngang lặp); đồng hồ nhỏ vàng góc trên phải | #0078E0, #FFFFFF, #FD8305, #FFC907 |
| A-SO-1 | icon | Huy hiệu tròn vàng viền trắng, số 1 màu xanh đậm ở giữa | #FFC907, #FFFFFF, #0B3D91 |
| A-SO-2 | icon | Huy hiệu tròn vàng viền trắng, số 2 màu xanh đậm ở giữa | #FFC907, #FFFFFF, #0B3D91 |
| A-SO-3 | icon | Huy hiệu tròn vàng viền trắng, số 3 màu xanh đậm ở giữa | #FFC907, #FFFFFF, #0B3D91 |
| A-THANH-TOC-DO | diagram | Sơ đồ cao (viewBox 600×700): Trái Đất xanh có mũi tên chạy ở trên; thanh dài xanh dương (Trái Đất 30 km/giây) nối tiếp một đoạn ngắn cam (+3 km/giây) nhấp nháy; tàu trắng nhỏ phía trên đoạn cam, lửa vàng ở đuôi | #0078E0, #FD8305, #FFFFFF, #FFC907 |
| A-DUONG-ELIP | diagram | Lớp phủ trùng toạ độ sơ đồ quỹ đạo 540×960: nửa elip vàng nét liền từ Trái Đất (trái) vòng xuống dưới tới quỹ đạo Sao Hỏa (phải); chấm tàu trắng chạy dọc đường | #FFC907, #FFFFFF |
| A-DUONG-THANG-GACH | diagram | Lớp phủ: đường thẳng nét đứt trắng từ Trái Đất tới chỗ hẹn bên phải, có dấu gạch chéo cam lớn ở giữa | #FFFFFF, #FD8305 |
| A-SAO-HOA-NAY | diagram | Lớp phủ: Sao Hỏa cam nằm trên quỹ đạo ngoài ở phía dưới bên trái (chỗ lúc phóng, đi trước Trái Đất 45°), viền vàng nhấp nháy | #FD8305, #FFC907, #FFFFFF |
| A-DAU-X | diagram | Lớp phủ: dấu X cam lớn đè lên chỗ Sao Hỏa đang đứng lúc phóng | #FD8305, #FFFFFF |
| A-NGAM-TRUOC | diagram | Lớp phủ: bóng mờ Sao Hỏa nét đứt ở chỗ hẹn bên phải (chỗ nó sẽ tới), vòng bia vàng nhấp nháy, mũi tên cong nét đứt trắng chỉ Sao Hỏa sẽ chạy từ chỗ cũ tới chỗ hẹn | #FD8305, #FFC907, #FFFFFF |
| A-LUC-HUT | diagram | Lớp phủ: bốn mũi tên trắng ngắn từ các điểm trên nửa elip chỉ vào Mặt Trời (lực hút), nhấp nháy | #FFFFFF, #FFC907 |
| A-GOC-45 | diagram | Lớp phủ: hai tia trắng từ tâm Mặt Trời tới Trái Đất và tới Sao Hỏa lúc phóng, cung tròn vàng giữa hai tia (góc 45°) | #FFFFFF, #FFC907 |
| A-TIN-HIEU | diagram | Lớp phủ: tàu trắng ở giữa nửa elip, gợn sóng tín hiệu trắng chạy từ tàu về Trái Đất (along ripple) | #FFFFFF, #FFC907 |
| A-NAN-DUONG | diagram | Lớp phủ: nửa elip vàng làm đường chuẩn; đường bay trắng hơi lệch ra rồi được nắn về ở ba chỗ có chớp lửa cam (nhấp nháy); chấm tàu chạy dọc | #FFC907, #FFFFFF, #FD8305 |
| A-DUOI-KIP | diagram | Lớp phủ: tàu trắng đang tới chỗ hẹn bên phải; Sao Hỏa cam ở ngay phía sau trên quỹ đạo, có vệt tốc độ và mũi tên vàng chỉ tới tàu (Sao Hỏa đuổi kịp, lớp Sao Hỏa nhích dần) | #FD8305, #FFC907, #FFFFFF |
| A-VUNG-HA-CANH | diagram | Lớp phủ trùng toạ độ cảnh bề mặt Sao Hỏa: elip nét đứt vàng (vùng hạ cánh) nằm trong lòng hố, chấm đích ở giữa nhấp nháy | #FFC907, #FFFFFF |
| A-BA-THE | diagram | Sơ đồ cao (viewBox 600×700): ba thẻ ngang bo tròn xếp dọc, mỗi thẻ có huy hiệu số vàng 1, 2, 3 ở trái và biểu tượng nhỏ trắng (hai hành tinh cùng chạy, bia ngắm, cờ lê nắn đường) ở phải; chữ thật đặt giữa thẻ | #0078E0, #FFC907, #FFFFFF, #0B3D91 |
| A-BINH-LUAN | icon | Bong bóng bình luận trắng lớn có ba chấm và trái tim cam nhỏ ở góc | #FFFFFF, #FD8305, #0B3D91 |
| A-NUT-THEO-DOI | ui | Nút bo tròn lớn màu vàng, chữ "THEO DÕI" màu tối đậm ở giữa, tự thiết kế — không dùng logo nền tảng nào | #FFC907, #5E270E |
| A-KHI-THAC-MAC | mascot | Khỉ chống cằm thắc mắc — ảnh bìa | #FFC907, #5E270E, #0078E0 |
| A-KHI-NGAC-NHIEN | mascot | Khỉ ôm má ngạc nhiên — vẫn hạ cánh trúng hố 45 km | #FFC907, #5E270E, #FD8305 |
| A-KHI-THICH-LAM | mascot | Khỉ giơ ngón cái — vùng hạ cánh chỉ chừng 8 km | #FFC907, #5E270E, #FD8305 |
| A-KHI-VUI | mascot | Khỉ reo vui — mời bình luận | #FFC907, #5E270E, #FD8305 |
| A-KHI-LOGO | mascot | Logo tròn Khỉ Khám Phá — góc ảnh bìa và cảnh kết | #FFC907, #5E270E, #0078E0, #669F2D |

## S01 · Móc

### S01-00 — *(im lặng)*

**S01-00-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Ảnh bìa: 24 km/giây, sao vẫn bắn trúng?

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-ANH-BIA | 0,0,100,100 |  |  |  |
| e9 | A-KHI-THAC-MAC | 58,58,26,14.63 |  |  |  |
| e10 | A-KHI-LOGO | 7,66,16,9 |  |  |  |

🔊 whoosh nhẹ ← e0.enter

*Ghi chú:* Ảnh bìa vẽ sẵn chữ; tĩnh, đủ ngay khung 0.

### S01-01 — Sao Hỏa lao quanh Mặt Trời hai mươi bốn ki lô mét mỗi giây.

**S01-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Sao Hỏa lao quanh Mặt Trời 24 km mỗi giây

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HE-MAT-TROI | 0,0,100,100 |  | shimmer |  |
| e2 | chữ "24 km mỗi giây" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.1 0.3s |  |  |

🔊 whoosh nhẹ ← e2.enter

*Ghi chú:* Hai hành tinh quay quanh Mặt Trời.

### S01-02 — Nhanh đến mức chưa đầy chín phút, nó đã băng qua bề rộng Trái Đất.

**S01-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Chưa đầy 9 phút băng qua bề rộng Trái Đất

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "chưa đầy 9 phút" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.1 0.3s |  |  |
| ⭐ e2 | A-SO-SANH-9-PHUT | 7,20,76,49.88 | scale_in @0 0.5s |  |  |

### S01-03 — Vậy mà con người vẫn đưa tàu xuống đúng một hố rộng bốn mươi lăm ki lô mét trên đó. Làm sao bắn trúng?

**S01-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Vẫn đưa tàu xuống đúng hố rộng 45 km — làm sao bắn trúng?

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-SAO-HOA-MAT | 0,0,100,100 |  | shimmer |  |
| e2 | chữ "hố rộng 45 km" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.15 0.3s |  |  |
| e3 | chữ "làm sao bắn trúng?" (label, 64px, #FFC907) | 7,69.5,76,5.2 | fade @0.5 0.3s |  |  |
| ⭐ e4 | A-KHI-NGAC-NHIEN | 58,52,26,14.63 | pop @0.5 0.4s |  |  |

*Ghi chú:* Khỉ ngạc nhiên (phản ứng 1).

## S02 · Bí mật 1: cùng chạy

### S02-01 — Bí mật thứ nhất: chính chúng ta cũng đang chạy.

**S02-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Bí mật 1: chính chúng ta cũng đang chạy

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-HE-MAT-TROI | 0,0,100,100 |  | shimmer |  |
| e2 | chữ "cùng chạy" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| ⭐ e3 | A-SO-1 | 62,20,20,11.25 | pop @0.05 0.4s |  |  |

🔊 pop ← e3.enter

### S02-02 — Trái Đất lao quanh Mặt Trời gần ba mươi ki lô mét mỗi giây, còn nhanh hơn Sao Hỏa.

**S02-02-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Trái Đất gần 30 km/giây, nhanh hơn Sao Hỏa

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HE-MAT-TROI | 0,0,100,100 |  | shimmer |  |
| e2 | chữ "Trái Đất: / gần 30 km/giây" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0.1 0.3s |  |  |

*Ghi chú:* Trái Đất quay nhanh hơn, vượt góc so với Sao Hỏa.

### S02-03 — Tên lửa đứng yên trên bệ phóng thật ra đã chạy cùng tốc độ đó.

**S02-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Tên lửa trên bệ phóng đã chạy sẵn cùng Trái Đất

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BE-PHONG | 0,0,100,100 |  | shimmer |  |
| e2 | chữ "tên lửa đã chạy sẵn" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.1 0.3s |  |  |

### S02-04 — Giống như trên xe khách đang chạy, bạn vẫn ném bóng cho bạn bên cạnh dễ dàng.

**S02-04-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Như ném bóng trên xe khách đang chạy

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-XE-KHACH | 0,0,100,100 |  | shimmer |  |
| e2 | chữ "như ném bóng trên xe" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.05 0.3s |  |  |

*Ghi chú:* Cây ngoài cửa lùi nhanh, bóng vẫn nảy qua lại dễ dàng.

### S02-05 — Nên tên lửa không phải đuổi Sao Hỏa từ con số không. Nó chỉ cần đẩy thêm một chút, rồi thả trôi.

**S02-05-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Không đuổi từ số không: đẩy thêm rồi thả trôi

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-HE-HOHMANN | 0,0,100,100 |  | shimmer |  |
| ⭐ e3 | A-DUONG-ELIP | 0,0,100,100 | draw @0.4 1.4s |  |  |
| e2 | chữ "chỉ cần đẩy thêm" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.45 0.3s |  |  |

### S02-06 — Nhanh hơn Trái Đất chừng ba ki lô mét mỗi giây là đủ để vươn ra tới quỹ đạo Sao Hỏa.

**S02-06-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Nhanh hơn Trái Đất chừng 3 km/giây là đủ

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "chỉ thêm khoảng / 3 km/giây" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| ⭐ e2 | A-THANH-TOC-DO | 7,20,76,49.88 | wipe @0.05 0.8s |  |  |
| e4 | chữ "Trái Đất: 30" (label, 48px, #FFFFFF) | 7,53,50,4.2 | fade @0.15 0.3s |  |  |
| e5 | chữ "+ 3" (label, 48px, #FFC907) | 60,53,23,4.2 | pop @0.35 0.4s |  |  |

🔊 pop ← e5.enter

## S03 · Bí mật 2: ngắm trước

### S03-01 — Bí mật thứ hai: không ai ngắm vào chỗ Sao Hỏa đang đứng.

**S03-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Bí mật 2: không ai ngắm chỗ Sao Hỏa đang đứng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-HE-HOHMANN | 0,0,100,100 |  | shimmer |  |
| e5 | A-SAO-HOA-NAY | 0,0,100,100 | fade @0 0.3s |  |  |
| e2 | chữ "bí mật 2: ngắm trước" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| ⭐ e3 | A-SO-2 | 62,20,20,11.25 | pop @0.05 0.4s |  |  |
| e4 | A-DAU-X | 0,0,100,100 | pop @0.6 0.4s |  |  |

🔊 pop ← e3.enter

### S03-02 — Các kỹ sư ngắm vào chỗ Sao Hỏa sẽ tới, sau gần bảy tháng bay.

**S03-02-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Ngắm vào chỗ Sao Hỏa sẽ tới sau gần 7 tháng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-HE-HOHMANN | 0,0,100,100 |  | shimmer |  |
| e5 | A-SAO-HOA-NAY | 0,0,100,100 |  |  |  |
| ⭐ e4 | A-NGAM-TRUOC | 0,0,100,100 | fade @0.3 0.3s |  |  |
| e2 | chữ "ngắm chỗ nó sẽ tới" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.1 0.3s |  |  |

### S03-03 — Như chuyền bóng cho bạn đang chạy: bạn ném vào khoảng trống phía trước.

**S03-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Như chuyền bóng vào khoảng trống trước bạn đang chạy

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SAN-BONG | 0,0,100,100 |  | shimmer |  |
| e2 | chữ "như chuyền bóng" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.05 0.3s |  |  |

### S03-04 — Nhiều người nghĩ tàu bay thẳng. Thật ra nó lượn nửa vòng elip quanh Mặt Trời, con đường tốn ít nhiên liệu nhất.

**S03-04-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Không bay thẳng: lượn nửa elip, tốn ít nhiên liệu nhất

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-HE-HOHMANN | 0,0,100,100 |  | shimmer |  |
| e3 | A-DUONG-THANG-GACH | 0,0,100,100 | fade @0 0.3s |  |  |
| ⭐ e4 | A-DUONG-ELIP | 0,0,100,100 | draw @0.4 1.6s |  |  |
| e2 | chữ "không bay thẳng: / lượn nửa elip" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0.05 0.3s |  |  |

### S03-05 — Suốt chặng đường, tàu gần như tắt máy. Lực hút của Mặt Trời tự uốn cong đường bay.

**S03-05-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Gần như tắt máy, Mặt Trời uốn cong đường bay

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-HE-HOHMANN | 0,0,100,100 |  | shimmer |  |
| e4 | A-DUONG-ELIP | 0,0,100,100 |  |  |  |
| ⭐ e3 | A-LUC-HUT | 0,0,100,100 | fade @0.45 0.3s |  |  |
| e2 | chữ "tắt máy, / Mặt Trời uốn cong" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S03-06 — Tàu Perseverance đã bay cong như thế suốt bốn trăm bảy mươi hai triệu ki lô mét, trong hai trăm lẻ ba ngày.

**S03-06-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Perseverance bay cong 472 triệu km trong 203 ngày

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-HE-HOHMANN | 0,0,100,100 |  | shimmer |  |
| e4 | A-DUONG-ELIP | 0,0,100,100 |  |  |  |
| ⭐ e2 | chữ "472 triệu km" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.35 0.3s |  |  |
| e3 | chữ "203 ngày" (label, 64px, #FFC907) | 7,69.5,76,5.2 | pop @0.65 0.4s |  |  |

🔊 pop ← e3.enter

### S03-07 — Lúc phóng, Sao Hỏa phải đi trước Trái Đất chừng bốn mươi lăm độ. Cứ hai mươi sáu tháng mới có một lần như vậy.

**S03-07-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Lúc phóng Sao Hỏa đi trước 45°; 26 tháng mới có một lần

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-HE-HOHMANN | 0,0,100,100 |  | shimmer |  |
| e5 | A-SAO-HOA-NAY | 0,0,100,100 |  |  |  |
| ⭐ e4 | A-GOC-45 | 0,0,100,100 | draw @0.1 0.8s |  |  |
| e2 | chữ "đi trước 45°" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.1 0.3s |  |  |
| e3 | chữ "26 tháng một lần" (label, 64px, #FFC907) | 7,69.5,76,5.2 | fade @0.5 0.3s |  |  |

## S04 · Bí mật 3: nắn đường

### S04-01 — Bí mật thứ ba: bắn rồi vẫn còn sửa được.

**S04-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Bí mật 3: bắn rồi vẫn còn sửa được

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-ANG-TEN | 0,0,100,100 |  | shimmer |  |
| e2 | chữ "nắn đường" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| ⭐ e3 | A-SO-3 | 62,20,20,11.25 | pop @0.05 0.4s |  |  |

🔊 pop ← e3.enter

### S04-02 — Những ăng ten khổng lồ trên Trái Đất theo dõi tàu liên tục, đo xem nó lệch bao nhiêu.

**S04-02-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Ăng ten khổng lồ theo dõi tàu liên tục

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-ANG-TEN | 0,0,100,100 |  | shimmer |  |
| e2 | chữ "ăng ten theo dõi" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.1 0.3s |  |  |

*Ghi chú:* Sóng tín hiệu chạy lên trời.

### S04-03 — Ở nửa đường, tín hiệu từ tàu đã mất hơn hai phút mới về tới Trái Đất.

**S04-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Nửa đường, tín hiệu mất hơn 2 phút mới về

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-HE-HOHMANN | 0,0,100,100 |  | shimmer |  |
| e4 | A-DUONG-ELIP | 0,0,100,100 |  |  |  |
| ⭐ e3 | A-TIN-HIEU | 0,0,100,100 | fade @0.15 0.3s |  |  |
| e2 | chữ "tín hiệu: hơn 2 phút" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.1 0.3s |  |  |

### S04-04 — Trên đường đi, tàu Perseverance chỉ đốt động cơ nhỏ ba lần để nắn lại đường bay.

**S04-04-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Perseverance chỉ đốt động cơ nhỏ 3 lần để nắn đường

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-HE-HOHMANN | 0,0,100,100 |  | shimmer |  |
| ⭐ e3 | A-NAN-DUONG | 0,0,100,100 | draw @0.2 1.2s |  |  |
| e2 | chữ "3 lần nắn đường" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.2 0.3s |  |  |

🔊 click ← e3.enter

### S04-05 — Kết quả: sau gần nửa tỉ ki lô mét, vùng hạ cánh dự kiến chỉ rộng chừng tám ki lô mét.

**S04-05-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Sau gần nửa tỉ km, vùng hạ cánh chỉ chừng 8 km

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-SAO-HOA-MAT | 0,0,100,100 |  | shimmer |  |
| ⭐ e3 | A-VUNG-HA-CANH | 0,0,100,100 | scale_in @0.4 0.5s |  |  |
| e2 | chữ "vùng hạ cánh: / chừng 8 km" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0.3 0.3s |  |  |
| e4 | A-KHI-THICH-LAM | 58,60,26,14.63 | pop @0.6 0.4s |  |  |

*Ghi chú:* Khỉ giơ ngón cái (phản ứng 2).

### S04-06 — Và bất ngờ nhất: ở chặng cuối, chính Sao Hỏa chạy nhanh hơn tàu, nó đuổi kịp tàu từ phía sau.

**S04-06-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Chặng cuối, Sao Hỏa chạy nhanh hơn, đuổi kịp tàu từ phía sau

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-HE-HOHMANN | 0,0,100,100 |  | shimmer |  |
| e4 | A-DUONG-ELIP | 0,0,100,100 |  |  |  |
| ⭐ e3 | A-DUOI-KIP | 0,0,100,100 | fade @0.3 0.3s |  |  |
| e2 | chữ "Sao Hỏa đuổi kịp tàu!" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.3 0.3s |  |  |

🔊 pop ← e3.enter

## S05 · Kết

### S05-01 — Vậy bí quyết là: cùng chạy, ngắm trước, và nắn đường.

**S05-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Bí quyết: cùng chạy, ngắm trước, nắn đường

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e2 | A-BA-THE | 7,20,76,49.88 | scale_in @0 0.4s |  |  |
| e3 | chữ "cùng chạy" (label, 56px, #FFFFFF) | 30,26.7,53,5.2 | fade @0.05 0.3s |  |  |
| e4 | chữ "ngắm trước" (label, 56px, #FFFFFF) | 30,42.3,53,5.2 | fade @0.15 0.3s |  |  |
| e5 | chữ "nắn đường" (label, 56px, #FFFFFF) | 30,58,53,5.2 | fade @0.3 0.3s |  |  |

### S05-02 — Nếu được gửi một món đồ lên Sao Hỏa, bạn sẽ gửi gì? Bình luận cho Khỉ biết nhé!

**S05-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Bạn sẽ gửi gì lên Sao Hỏa? Bình luận

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-HE-MAT-TROI | 0,0,100,100 |  | shimmer |  |
| e7 | chữ "bạn sẽ gửi gì?" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| e6 | A-BINH-LUAN | 9,22,44,13.92 | pop @0.3 0.4s | bob |  |
| ⭐ e8 | A-KHI-VUI | 58,60,26,14.63 | pop @0.5 0.4s |  |  |

🔊 pop ← e8.enter

*Ghi chú:* Khỉ vui (phản ứng 3).

### S05-03 — Theo dõi kênh để Khỉ khám phá cùng bạn thêm nhiều điều thú vị nhé!

**S05-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0078E0
*Mục đích:* Cảm ơn người xem và mời theo dõi kênh

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e4 | A-KHI-LOGO | 17,13,50,28.1 | scale_in @0 0.4s |  |  |
| e3 | chữ "Cảm ơn bạn / đã xem!" (title, 96px, #FFC907) | 7,44,76,14.5 | fade @0.1 0.3s |  |  |
| ⭐ e1 | A-NUT-THEO-DOI | 19,62,46,9 | pop @0.3 0.4s | pulse |  |
| e5 | chữ "Giọng đọc tạo bằng AI" (label, 30px, #FFFFFF) | 7,96,76,2.6 | fade @0.1 0.3s |  |  |

🔊 click ← e1.enter
