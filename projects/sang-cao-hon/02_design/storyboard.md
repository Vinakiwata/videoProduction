# Storyboard — Buổi sáng bạn cao hơn buổi tối

> Sinh tự động từ `storyboard.yaml` bằng `python -m vp design view`. Ảnh phác thảo: `storyboard.png`, `frames/`.

- **Bảng màu:** #0078E0, #FFC907, #FFFFFF, #5E270E, #FD8305, #669F2D, #0B3D91
- **Font:** Be Vietnam Pro / Be Vietnam Pro
- **Phong cách:** Minh hoạ phẳng (flat), nét tròn, bóng đổ nhẹ. Cảnh phòng ngủ màu tự nhiên — bạn nhỏ áo cam đứng sát thước đo trên tường, buổi sáng nắng qua cửa sổ / buổi tối trăng; vạch vàng buổi sáng trên đỉnh đầu, vạch trắng buổi tối thấp hơn; cột sống hiện mờ trên lưng; bạn nhỏ ngủ trong chăn; sơ đồ (đĩa đệm bị ép, cột sống sáng/tối, đĩa phồng lại, cột giờ đầu, thìa và đũa) dùng bảng màu Khỉ Khám Phá trên nền xanh đậm

## Thư viện asset

| Mã | Loại | Mô tả | Màu |
|---|---|---|---|
| A-PHONG-SANG | scene | Phòng ngủ buổi sáng: tường xanh nhạt, sàn gỗ, cửa sổ có mặt trời; thước đo trắng trên tường; bạn nhỏ áo cam đứng sát thước, vạch vàng ngang đỉnh đầu | #0A2A66, #145A9E, #3FA7E0, #5B7DB1, #6B4A2E, #8A5A2B, #8AA6CF, #E3BC78, #F2D49B, #FF7A2F, #FFC907, #FFFFFF |
| A-PHONG-TOI | scene | Cùng phòng buổi tối, trăng ngoài cửa sổ: bạn nhỏ đứng chỗ cũ, đỉnh đầu ngang vạch trắng thấp hơn vạch vàng buổi sáng | #0A2A66, #145A9E, #5B7DB1, #6B4A2E, #8A5A2B, #8AA6CF, #E3BC78, #F2D49B, #FF7A2F, #FFC907, #FFFFFF |
| A-PHONG-XRAY | scene | Cùng phòng buổi sáng: cột sống hiện mờ trên lưng bạn nhỏ — đốt trắng xen đĩa đệm vàng | #0A2A66, #145A9E, #3FA7E0, #5B7DB1, #6B4A2E, #8A5A2B, #8AA6CF, #E3BC78, #F2D49B, #FF7A2F, #FFC907, #FFFFFF |
| A-PHONG-DONGHO | scene | Cùng phòng buổi sáng, thêm đồng hồ tròn trên tường cạnh thước đo | #0A2A66, #145A9E, #3FA7E0, #5B7DB1, #6B4A2E, #8A5A2B, #8AA6CF, #E3BC78, #F2D49B, #FF7A2F, #FFC907, #FFFFFF |
| A-NAM-NGU | scene | Phòng tối: bạn nhỏ ngủ trên giường gỗ, đắp chăn xanh, mắt nhắm; chữ z bay lên; trăng ngoài cửa sổ | #0A2A66, #1F7FC4, #6B4A2E, #8A5A2B, #8AA6CF, #E3BC78, #F2D49B, #FF7A2F, #FFC907, #FFFFFF |
| A-DIA-EP | diagram | Sơ đồ cao: ba đốt sống trắng xen hai đĩa đệm vàng dẹt; mũi tên cam ép xuống; giọt nước xanh thoát ra hai bên | #0078E0, #FD8305, #FFC907, #FFFFFF |
| A-COT-SONG | diagram | Sơ đồ cao: hai cột sống cạnh nhau — buổi sáng đĩa dày, buổi tối đĩa mỏng nên cột thấp hơn; vạch vàng nét đứt ở đỉnh cột sáng, mũi tên cam chỉ phần hụt | #FD8305, #FFC907, #FFFFFF |
| A-DIA-PHONG | diagram | Sơ đồ cao: ba đốt sống xen hai đĩa đệm vàng dày; giọt nước xanh đi vào từ hai bên | #0078E0, #FFC907, #FFFFFF |
| A-GIO-DAU | diagram | Sơ đồ cao: hai cột — cột vàng 'giờ đầu' cao hơn cột trắng 'cả ngày còn lại'; mặt trời mọc trên cột vàng | #FFC907, #FFFFFF |
| A-THIA-DUA | diagram | Sơ đồ cao: một chiếc thìa trắng và đôi đũa vàng đặt cạnh nhau | #FFC907, #FFFFFF |
| A-BINH-LUAN | icon | Bong bóng bình luận trắng, trái tim cam nhấp nháy; chữ là phần tử chữ thật đặt lên | #FD8305, #FFFFFF |
| A-NUT-THEO-DOI | ui | Nút bo tròn vàng chữ "THEO DÕI" màu tối, tự thiết kế | #5E270E, #FFC907 |
| A-KHI-NGAC-NHIEN | mascot | Khỉ ngạc nhiên — hụt gần 2 cm | #FFC907, #5E270E, #FD8305 |
| A-KHI-DOC-SACH | mascot | Khỉ đọc sách — đo cùng một giờ | #FFC907, #5E270E, #FD8305 |
| A-KHI-VUI | mascot | Khỉ vui — mời đo và bình luận | #FFC907, #5E270E, #FD8305 |
| A-KHI-LOGO | mascot | Logo tròn Khỉ Khám Phá — cảnh kết | #FFC907, #5E270E, #0078E0, #669F2D |

## S01 · Móc

### S01-01 — Buổi sáng bạn cao hơn buổi tối.

**S01-01-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Điều bất ngờ về chính cơ thể bạn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-PHONG-SANG | 0,0,100,100 |  |  |  |
| e2 | chữ "sáng cao hơn tối" (label, 72px, #FFC907) | 7,12,76,6 |  |  |  |
| e9 | chữ "Bí mật cơ thể #2" (label, 48px, #FFFFFF) | 7,20,44,4.2 |  |  |  |

🔊 whoosh nhẹ ← e0.enter

*Ghi chú:* Khung móc kiêm ảnh đại diện: bạn nhỏ đứng sát thước đo, vạch vàng trên đầu, chữ móc và nhãn loạt hiện sẵn ở khung 0.

### S01-02 — Có người thấp đi gần hai xăng ti mét chỉ sau một ngày.

**S01-02-a** · span [0, 0.5] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Buổi tối thấp hơn vạch sáng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-PHONG-TOI | 0,0,100,100 |  |  |  |
| e2 | chữ "tối: hụt / gần 2 cm" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

**S01-02-b** · span [0.5, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Khỉ ngạc nhiên

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-PHONG-TOI | 0,0,100,100 |  |  |  |
| e2 | chữ "tối: hụt / gần 2 cm" (label, 72px, #FFC907) | 7,12,76,10.5 |  |  |  |
| ⭐ e7 | A-KHI-NGAC-NHIEN | 8,44,24,13.5 | pop @0.05 0.4s |  |  |

🔊 pop ← e7.enter

*Ghi chú:* Khỉ ngạc nhiên (phản ứng 1).

## S02 · Thủ phạm

### S02-01 — Thủ phạm là những miếng đệm mềm nằm giữa các đốt sống, gọi là đĩa đệm.

**S02-01-a** · span [0, 0.5] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Thủ phạm ở cột sống

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-PHONG-SANG | 0,0,100,100 |  |  |  |
| e2 | chữ "thủ phạm: / đĩa đệm" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

**S02-01-b** · span [0.5, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Đĩa đệm giữa các đốt sống

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-PHONG-XRAY | 0,0,100,100 |  |  |  |
| e2 | chữ "thủ phạm: / đĩa đệm" (label, 72px, #FFC907) | 7,12,76,10.5 |  |  |  |
| e3 | chữ "đĩa đệm" (label, 48px, #FFC907) | 8,52,26,4.2 | fade @0 0.3s |  |  |

### S02-02 — Cả ngày bạn đứng, đi, ngồi, sức nặng cơ thể ép nước ra khỏi đĩa đệm.

**S02-02-a** · span [0, 0.5] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Cả ngày đứng, đi, ngồi

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-PHONG-XRAY | 0,0,100,100 |  |  |  |
| e2 | chữ "sức nặng / ép nước ra" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

**S02-02-b** · span [0.5, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Đĩa bị ép, nước thoát ra

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "sức nặng / ép nước ra" (label, 72px, #FFC907) | 7,12,76,10.5 |  |  |  |
| ⭐ e2 | A-DIA-EP | 7,22,76,49.88 | scale_in @0 0.5s |  |  |

### S02-03 — Mỗi đĩa chỉ xẹp một chút, nhưng cộng cả cột sống lại thì thành cả xăng ti mét.

**S02-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Cộng cả cột sống lại

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "cộng lại: / cả xăng ti mét" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| ⭐ e2 | A-COT-SONG | 7,22,76,49.88 | scale_in @0 0.5s |  |  |
| e4 | chữ "sáng" (label, 48px, #FFC907) | 20.8,68.3,18,4.2 | fade @0.2 0.3s |  |  |
| e5 | chữ "tối" (label, 48px, #FFFFFF) | 53.2,68.3,14,4.2 | fade @0.4 0.3s |  |  |

## S03 · Hồi phục và điều lạ

### S03-01 — Đêm nằm ngủ, cột sống không phải gánh nặng, đĩa đệm hút nước phồng trở lại.

**S03-01-a** · span [0, 0.5] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Đêm nằm ngủ

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NAM-NGU | 0,0,100,100 |  |  |  |
| e2 | chữ "ngủ: đĩa đệm / phồng lại" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

**S03-01-b** · span [0.5, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Đĩa hút nước phồng lại

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "ngủ: đĩa đệm / phồng lại" (label, 72px, #FFC907) | 7,12,76,10.5 |  |  |  |
| ⭐ e2 | A-DIA-PHONG | 7,22,76,49.88 | scale_in @0 0.5s |  |  |

### S03-02 — Lạ hơn, hơn một nửa phần hụt xảy ra ngay trong giờ đầu sau khi bạn rời giường.

**S03-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Hơn nửa phần hụt trong giờ đầu

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "giờ đầu: / hụt hơn một nửa" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| ⭐ e2 | A-GIO-DAU | 7,22,76,49.88 | scale_in @0 0.5s |  |  |
| e4 | chữ "giờ đầu" (label, 48px, #FFC907) | 19.7,67.6,24,4.2 | fade @0.3 0.3s |  |  |
| e5 | chữ "còn lại" (label, 48px, #FFFFFF) | 47.6,67.6,24,4.2 | fade @0.5 0.3s |  |  |

### S03-03 — Vì vậy, muốn so chiều cao cho chuẩn, hãy đo vào cùng một giờ.

**S03-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Đo cùng một giờ

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-PHONG-DONGHO | 0,0,100,100 |  |  |  |
| e3 | chữ "đo cùng một giờ" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| e7 | A-KHI-DOC-SACH | 60,50,20,11.25 | pop @0.2 0.4s |  |  |

*Ghi chú:* Khỉ đọc sách (phản ứng 2).

## S04 · Kết

### S04-01 — Tối nay đo, sáng mai đo lại, bạn hụt bao nhiêu? Bình luận cho Khỉ nhé!

**S04-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Phép thử tự làm và bình luận

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-PHONG-TOI | 0,0,100,100 |  |  |  |
| e7 | chữ "tối nay đo, / sáng mai đo" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| e6 | A-BINH-LUAN | 40,58,42,13.29 | pop @0.15 0.4s |  |  |
| e9 | chữ "… mm?" (label, 64px, #FFC907) | 43,61,36,6 | fade @0.2 0.3s |  |  |
| ⭐ e8 | A-KHI-VUI | 8,44,22,12.38 | pop @0.4 0.4s |  |  |

🔊 pop ← e8.enter

*Ghi chú:* Khỉ vui (phản ứng 3).

### S04-02 — Tập sau: thìa sắt và đũa gỗ cùng nhiệt độ, sao thìa lại lạnh hơn?

**S04-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Hứa tập sau: thìa sắt và đũa gỗ

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "tập sau: thìa / lạnh hơn đũa?" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| ⭐ e2 | A-THIA-DUA | 7,22,76,49.88 | scale_in @0 0.5s |  |  |

### S04-03 — Theo dõi Khỉ Khám Phá để cùng khám phá thêm nhiều điều thú vị nhé!

**S04-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0078E0
*Mục đích:* Cảm ơn người xem và mời theo dõi kênh

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e4 | A-KHI-LOGO | 17,13,50,28.1 | scale_in @0 0.4s |  |  |
| e3 | chữ "Cảm ơn bạn / đã xem!" (title, 96px, #FFC907) | 7,44,76,14.5 | fade @0 0.3s |  |  |
| ⭐ e1 | A-NUT-THEO-DOI | 19,62,46,9 | pop @0.25 0.4s | pulse |  |
| e5 | chữ "Giọng đọc tạo bằng AI" (label, 30px, #FFFFFF) | 7,96,76,2.6 | fade @0 0.3s |  |  |

🔊 click ← e1.enter
