# Storyboard — Một đám mây nặng bằng một trăm con voi

> Sinh tự động từ `storyboard.yaml` bằng `python -m vp design view`. Ảnh phác thảo: `storyboard.png`, `frames/`.

- **Bảng màu:** #0078E0, #FFC907, #FFFFFF, #5E270E, #FD8305, #669F2D, #0B3D91
- **Font:** Be Vietnam Pro / Be Vietnam Pro
- **Phong cách:** Minh hoạ phẳng (flat), nét tròn, bóng đổ nhẹ. Cảnh sân cỏ dưới bầu trời xanh màu tự nhiên — bạn nhỏ áo cam ngồi trên gốc cây giơ tay chỉ đám mây trắng; cận cảnh bạn nhỏ ngước nhìn, bóng voi mờ trong mây; khung lập phương quanh mây; 100 con voi xám trên đồng cỏ; sơ đồ (kính lúp soi giọt mây cạnh sợi tóc, giọt rơi chậm cạnh thước, khí ấm đẩy giọt lên, triệu giọt thành hạt mưa, thước đo chiều cao sáng/tối) dùng bảng màu Khỉ Khám Phá trên nền xanh đậm

## Thư viện asset

| Mã | Loại | Mô tả | Màu |
|---|---|---|---|
| A-SAN-NHA | scene | Sân cỏ xanh dưới trời xanh, đồi thấp, một cây tròn; đám mây trắng lớn trôi chậm; bạn nhỏ tóc búi áo cam ngồi trên gốc cây, giơ tay chỉ lên mây | #0A2A66, #145A9E, #1F7FC4, #2F7A3A, #3FA7E0, #4A98D6, #5AA84C, #6B4A2E, #7CC36A, #8A5A2B, #E3BC78, #F2D49B, #FF7A2F, #FFC907, #FFFFFF |
| A-NGUOC-NHIN | scene | Cận cảnh: mặt bạn nhỏ ở đáy khung ngước nhìn; đám mây trắng khổng lồ ngay trên đầu, bên trong có bóng 4 con voi xám mờ | #0A2A66, #1F7FC4, #3FA7E0, #6B4A2E, #B4B4BC, #E3BC78, #F2D49B, #FF7A2F, #FFC907, #FFFFFF |
| A-SAN-KHOI | scene | Cùng sân cỏ: khung lập phương nét đứt trắng bao quanh đám mây (mỗi cạnh 1 km) | #0A2A66, #145A9E, #1F7FC4, #2F7A3A, #3FA7E0, #4A98D6, #5AA84C, #6B4A2E, #7CC36A, #8A5A2B, #E3BC78, #F2D49B, #FF7A2F, #FFC907, #FFFFFF |
| A-SAN-VOI | scene | Cùng bầu trời và mây; đồng cỏ phía dưới có 100 con voi xám hoạt hình xếp 10 hàng × 10 | #0A2A66, #1F7FC4, #2F7A3A, #3FA7E0, #4A98D6, #5AA84C, #5E5E66, #6B4A2E, #7CC36A, #8C8C94, #FFFFFF |
| A-GIOT-TOC | diagram | Sơ đồ cao: kính lúp viền trắng soi vào mây — các giọt nước trắng li ti; một sợi tóc vàng to vắt ngang trông như khúc gỗ | #0078E0, #FFC907, #FFFFFF |
| A-GIOT-ROI | diagram | Sơ đồ cao: thước dọc trắng có vạch; một giọt nước trắng rơi rất chậm cạnh thước; vệt nắng vàng nhạt có hạt bụi lơ lửng | #FFC907, #FFFFFF |
| A-KHI-AM | diagram | Sơ đồ cao: dải mặt đất cam ấm ở đáy, ba mũi tên khí cam uốn lượn bay lên, các giọt trắng lơ lửng phía trên | #FD8305, #FFFFFF |
| A-GIOT-MUA | diagram | Sơ đồ cao: vòng giọt trắng nhỏ chụm vào giữa, một hạt mưa xanh to rơi xuống | #0078E0, #FFFFFF |
| A-THUOC-DO | diagram | Sơ đồ cao: thước đo chiều cao; vạch vàng buổi sáng (mặt trời) cao hơn vạch trắng nét đứt buổi tối (mặt trăng) | #FFC907, #FFFFFF |
| A-BINH-LUAN | icon | Bong bóng bình luận trắng, trái tim cam nhấp nháy; chữ là phần tử chữ thật đặt lên | #FD8305, #FFFFFF |
| A-NUT-THEO-DOI | ui | Nút bo tròn vàng chữ "THEO DÕI" màu tối, tự thiết kế | #5E270E, #FFC907 |
| A-KHI-NGAC-NHIEN | mascot | Khỉ ngạc nhiên — mây nặng thế mà không rơi | #FFC907, #5E270E, #FD8305 |
| A-KHI-DOC-SACH | mascot | Khỉ đọc sách — bí mật ở giọt nước | #FFC907, #5E270E, #FD8305 |
| A-KHI-VUI | mascot | Khỉ vui — mời bình luận | #FFC907, #5E270E, #FD8305 |
| A-KHI-LOGO | mascot | Logo tròn Khỉ Khám Phá — cảnh kết | #FFC907, #5E270E, #0078E0, #669F2D |

## S01 · Móc

### S01-01 — Một đám mây nặng bằng một trăm con voi.

**S01-01-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Con số khổng lồ trên hình nhẹ tênh

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SAN-NHA | 0,0,100,100 |  |  |  |
| e2 | chữ "mây nặng bằng / 100 con voi" (label, 72px, #FFC907) | 7,12,76,10.5 |  |  |  |
| e9 | chữ "Khổng lồ mà vẫn… #3" (label, 48px, #FFFFFF) | 7,27,56,4.2 |  |  |  |

🔊 whoosh nhẹ ← e0.enter

*Ghi chú:* Khung móc kiêm ảnh đại diện: bạn nhỏ chỉ lên mây, mây trôi, chữ móc và nhãn loạt hiện sẵn ở khung 0.

### S01-02 — Vậy mà nó vẫn lơ lửng ngay trên đầu bạn, không hề rơi.

**S01-02-a** · span [0, 0.5] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Mây ngay trên đầu, voi trong mây

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NGUOC-NHIN | 0,0,100,100 |  |  |  |
| e2 | chữ "vẫn lơ lửng / trên đầu bạn" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

**S01-02-b** · span [0.5, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Khỉ ngạc nhiên: sao không rơi

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-SAN-NHA | 0,0,100,100 |  |  |  |
| e2 | chữ "vẫn lơ lửng / trên đầu bạn" (label, 72px, #FFC907) | 7,12,76,10.5 |  |  |  |
| ⭐ e7 | A-KHI-NGAC-NHIEN | 58,44,24,13.5 | pop @0.05 0.4s |  |  |

🔊 pop ← e7.enter

*Ghi chú:* Khỉ ngạc nhiên (phản ứng 1).

## S02 · Phép tính

### S02-01 — Một đám mây trắng cỡ một ki lô mét mỗi chiều chứa khoảng năm trăm tấn nước.

**S02-01-a** · span [0, 0.5] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Mây cỡ 1 km mỗi chiều

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SAN-KHOI | 0,0,100,100 |  |  |  |
| e2 | chữ "mây 1 km: / 500 tấn nước" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| e3 | chữ "1 km" (label, 48px, #FFC907) | 34,42.5,20,4.2 | fade @0.1 0.3s |  |  |

**S02-01-b** · span [0.5, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* 500 tấn nước

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-SAN-KHOI | 0,0,100,100 |  |  |  |
| e2 | chữ "mây 1 km: / 500 tấn nước" (label, 64px, #FFC907) | 7,12,76,10.5 |  |  |  |
| e3 | chữ "1 km" (label, 48px, #FFC907) | 34,42.5,20,4.2 | fade @0 0.3s |  |  |
| ⭐ e4 | chữ "500 tấn" (label, 72px, #FFC907) | 27,31,36,6 | pop @0.05 0.4s |  |  |

### S02-02 — Một con voi nặng chừng năm tấn, vậy là đủ một trăm con.

**S02-02-a** · span [0, 0.5] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Voi 5 tấn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SAN-VOI | 0,0,100,100 |  |  |  |
| e2 | chữ "500 : 5 = / 100 voi" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

**S02-02-b** · span [0.5, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* 500 : 5 = 100 con voi

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-SAN-VOI | 0,0,100,100 |  |  |  |
| ⭐ e2 | chữ "500 : 5 = / 100 voi" (label, 72px, #FFC907) | 7,12,76,10.5 |  |  |  |

## S03 · Vì sao không rơi

### S03-01 — Bí mật nằm ở giọt nước: mỗi giọt mây còn nhỏ hơn bề dày sợi tóc.

**S03-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Giọt mây nhỏ hơn sợi tóc

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "nhỏ hơn sợi tóc" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| ⭐ e2 | A-GIOT-TOC | 7,22,76,49.88 | scale_in @0 0.5s |  |  |
| e4 | chữ "sợi tóc" (label, 48px, #FFC907) | 55.5,28.4,22,4.2 | fade @0.4 0.3s |  |  |
| e5 | chữ "giọt mây" (label, 48px, #FFFFFF) | 29.5,61.9,26,4.2 | fade @0.4 0.3s |  |  |
| e7 | A-KHI-DOC-SACH | 62,58,20,11.25 | pop @0.2 0.4s |  |  |

*Ghi chú:* Khỉ đọc sách (phản ứng 2).

### S03-02 — Giọt nhỏ đến mức không khí cản lại, nó chỉ rơi khoảng một xăng ti mét mỗi giây.

**S03-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Rơi chỉ 1 cm mỗi giây

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "rơi 1 cm mỗi giây" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| ⭐ e2 | A-GIOT-ROI | 7,22,76,49.88 | scale_in @0 0.5s |  |  |
| e4 | chữ "1 cm" (label, 48px, #FFC907) | 11.7,64.8,16,4.2 | fade @0.3 0.3s |  |  |

### S03-03 — Trong khi luồng khí ấm bên dưới luôn đẩy ngược lên, giữ cả đàn voi nước lơ lửng.

**S03-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Khí ấm đẩy lên giữ giọt

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "khí ấm đẩy lên" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| ⭐ e2 | A-KHI-AM | 7,22,76,49.88 | scale_in @0 0.5s |  |  |
| e4 | chữ "mặt đất ấm" (label, 48px, #FFFFFF) | 29,61.9,32,4.2 | fade @0.3 0.3s |  |  |

### S03-04 — Chỉ khi khoảng một triệu giọt nhập lại thành một hạt mưa, mây mới trút xuống.

**S03-04-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* 1 triệu giọt thành 1 hạt mưa

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "1 triệu giọt = / 1 hạt mưa" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| ⭐ e2 | A-GIOT-MUA | 7,22,76,49.88 | scale_in @0 0.5s |  |  |

## S04 · Kết

### S04-01 — Đám mây to nhất bạn từng thấy nặng bao nhiêu con voi? Bình luận cho Khỉ nhé!

**S04-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Bình luận đoán số voi

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-SAN-NHA | 0,0,100,100 |  |  |  |
| e7 | chữ "mây bạn thấy / nặng mấy con voi?" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| e6 | A-BINH-LUAN | 32,61,44,13.92 | pop @0.15 0.4s |  |  |
| e9 | chữ "… con voi?" (label, 64px, #FFC907) | 35,64,38,6 | fade @0.2 0.3s |  |  |
| ⭐ e8 | A-KHI-VUI | 58,44,24,13.5 | pop @0.4 0.4s |  |  |

🔊 pop ← e8.enter

*Ghi chú:* Khỉ vui (phản ứng 3).

### S04-02 — Tập sau: buổi sáng bạn cao hơn buổi tối tới hai xăng ti mét.

**S04-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Hứa tập sau: sáng cao hơn 2 cm

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "sáng cao hơn / tối 2 cm" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| ⭐ e2 | A-THUOC-DO | 7,22,76,49.88 | scale_in @0 0.5s |  |  |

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
