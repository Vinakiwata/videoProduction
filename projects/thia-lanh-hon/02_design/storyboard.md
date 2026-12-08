# Storyboard — Thìa sắt và đũa gỗ lạnh như nhau

> Sinh tự động từ `storyboard.yaml` bằng `python -m vp design view`. Ảnh phác thảo: `storyboard.png`, `frames/`.

- **Bảng màu:** #0078E0, #FFC907, #FFFFFF, #5E270E, #FD8305, #669F2D, #0B3D91
- **Font:** Be Vietnam Pro / Be Vietnam Pro
- **Phong cách:** Minh hoạ phẳng (flat), nét tròn, bóng đổ nhẹ. Cảnh màu tự nhiên — bạn nhỏ áo cam ngồi sau bàn ăn, thìa sắt và đôi đũa gỗ trên bàn; mặt bàn gỗ nhìn từ trên với hai bàn tay hoạt hình (tay áo cam) chạm thìa và đũa; hai nhiệt kế vạch bằng nhau; cận một bàn tay đặt lên thìa (hơi ấm chạy đi, vạch lạnh) và lên đũa (quầng ấm ở yên); thìa đũa ngoài nắng gắt có sóng nóng; sơ đồ lông vũ tập sau dùng bảng màu Khỉ Khám Phá trên nền xanh đậm

## Thư viện asset

| Mã | Loại | Mô tả | Màu |
|---|---|---|---|
| A-BAN-AN | scene | Bếp tường gạch xanh: bạn nhỏ áo cam ngồi sau bàn ăn gỗ, miệng tròn ngạc nhiên; trên bàn có thìa sắt và đôi đũa gỗ | #0A2A66, #145A9E, #5B7DB1, #6B4A2E, #8A5A2B, #8AA6CF, #B4B4BC, #E3BC78, #F2D49B, #FF7A2F, #FFC907, #FFFFFF |
| A-CHAM-TAY | scene | Mặt bàn gỗ nhìn từ trên: thìa sắt bên trái, đôi đũa gỗ bên phải; hai bàn tay hoạt hình (tay áo cam) từ dưới lên, đầu ngón chạm thìa và đũa; vạch lạnh xanh quanh thìa | #0A2A66, #3FA7E0, #6B4A2E, #8A5A2B, #B4B4BC, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-CHAM-AM | scene | Cùng mặt bàn và hai bàn tay; mũi tên hơi ấm cam đi từ đầu ngón sang thìa và đũa | #0A2A66, #6B4A2E, #8A5A2B, #B4B4BC, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-NHIET-KE | scene | Cùng mặt bàn: thìa, đũa và hai nhiệt kế nằm cạnh, vạch cam bằng nhau, đường nét đứt trắng nối hai vạch | #5B7DB1, #6B4A2E, #8A5A2B, #B4B4BC, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-DA-MAT | scene | Cận một bàn tay trên mặt bàn gỗ: quầng ấm cam nhạt quanh đầu ngón, hai sợi hơi ấm bốc lên | #0A2A66, #6B4A2E, #8A5A2B, #E3BC78, #F2D49B, #FF7A2F |
| A-SAT-DAN | scene | Cận bàn tay, đầu ngón đặt lên cán thìa sắt nằm ngang: chấm hơi ấm cam chạy dọc thìa đi mất, vạch lạnh xanh trên đầu ngón | #0A2A66, #3FA7E0, #6B4A2E, #8A5A2B, #B4B4BC, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-GO-DAN | scene | Cận bàn tay, đầu ngón đặt lên đôi đũa gỗ nằm ngang: quầng ấm cam ở yên quanh đầu ngón | #0A2A66, #6B4A2E, #8A5A2B, #E3BC78, #F2D49B, #FF7A2F |
| A-NANG-NONG | scene | Ngoài trời nắng gắt: bàn gỗ trên cỏ, thìa và đũa trên bàn, sóng nóng cam bốc lên trên thìa, mặt trời lớn | #3FA7E0, #6B4A2E, #7CC36A, #8A5A2B, #B4B4BC, #E3BC78, #F2D49B, #FF7A2F, #FFC907, #FFFFFF |
| A-LONG-VU | diagram | Sơ đồ cao: chiếc lông vũ trắng có gân xanh và dấu hỏi vàng | #0078E0, #FFC907, #FFFFFF |
| A-BINH-LUAN | icon | Bong bóng bình luận trắng, trái tim cam nhấp nháy; chữ là phần tử chữ thật đặt lên | #FD8305, #FFFFFF |
| A-NUT-THEO-DOI | ui | Nút bo tròn vàng chữ "THEO DÕI" màu tối, tự thiết kế | #5E270E, #FFC907 |
| A-KHI-NGAC-NHIEN | mascot | Khỉ ngạc nhiên — tay bảo thìa lạnh hơn | #FFC907, #5E270E, #FD8305 |
| A-KHI-DOC-SACH | mascot | Khỉ đọc sách — nắng gắt thì ngược lại | #FFC907, #5E270E, #FD8305 |
| A-KHI-VUI | mascot | Khỉ vui — mời thử và bình luận | #FFC907, #5E270E, #FD8305 |
| A-KHI-LOGO | mascot | Logo tròn Khỉ Khám Phá — cảnh kết | #FFC907, #5E270E, #0078E0, #669F2D |

## S01 · Móc

### S01-01 — Thìa sắt và đũa gỗ lạnh như nhau.

**S01-01-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Khẳng định trái với cảm giác

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BAN-AN | 0,0,100,100 |  |  |  |
| e2 | chữ "thìa và đũa / lạnh như nhau" (label, 72px, #FFC907) | 7,12,76,10.5 |  |  |  |
| e9 | chữ "Não bạn đang lừa bạn #2" (label, 48px, #FFFFFF) | 7,24,72,4.2 |  |  |  |

🔊 whoosh nhẹ ← e0.enter

*Ghi chú:* Khung móc kiêm ảnh đại diện: bạn nhỏ bên bàn ăn, thìa và đũa, chữ móc và nhãn loạt hiện sẵn ở khung 0.

### S01-02 — Vậy mà tay bạn cứ khẳng định thìa lạnh hơn hẳn.

**S01-02-a** · span [0, 0.5] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Tay chạm thìa thấy lạnh

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-CHAM-TAY | 0,0,100,100 |  |  |  |
| e2 | chữ "thìa / lạnh hơn?!" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

**S01-02-b** · span [0.5, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Khỉ ngạc nhiên

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-CHAM-TAY | 0,0,100,100 |  |  |  |
| e2 | chữ "thìa / lạnh hơn?!" (label, 72px, #FFC907) | 7,12,76,10.5 |  |  |  |
| ⭐ e7 | A-KHI-NGAC-NHIEN | 37,36,22,12.38 | pop @0.05 0.4s |  |  |

🔊 pop ← e7.enter

*Ghi chú:* Khỉ ngạc nhiên (phản ứng 1).

## S02 · Da không phải nhiệt kế

### S02-01 — Để trong cùng một phòng, cả hai đều bằng nhiệt độ phòng.

**S02-01-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Cùng nhiệt độ phòng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NHIET-KE | 0,0,100,100 |  |  |  |
| e2 | chữ "cùng nhiệt / độ phòng" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S02-02 — Bí mật là da bạn không đo nhiệt độ đồ vật, nó chỉ biết chính nó đang mất nhiệt nhanh hay chậm.

**S02-02-a** · span [0, 0.45] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Da không đo nhiệt độ đồ vật

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-CHAM-TAY | 0,0,100,100 |  |  |  |
| e2 | chữ "da chỉ biết: mất / nhiệt nhanh hay chậm" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

**S02-02-b** · span [0.45, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Da chỉ biết mình mất nhiệt

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-DA-MAT | 0,0,100,100 |  |  |  |
| e2 | chữ "da chỉ biết: mất / nhiệt nhanh hay chậm" (label, 64px, #FFC907) | 7,12,76,10.5 |  |  |  |

### S02-03 — Tay bạn ấm hơn cả thìa lẫn đũa, nên hơi ấm luôn chảy từ tay sang.

**S02-03-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Hơi ấm chảy từ tay sang

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-CHAM-AM | 0,0,100,100 |  |  |  |
| e2 | chữ "hơi ấm: tay / sang đồ vật" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

## S03 · Sắt nhanh, gỗ chậm

### S03-01 — Sắt dẫn nhiệt rất nhanh, kéo hơi ấm khỏi ngón tay ồ ạt, da nguội đi, não báo: lạnh!

**S03-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Sắt kéo hơi ấm nhanh

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SAT-DAN | 0,0,100,100 |  |  |  |
| e2 | chữ "sắt: kéo hơi / ấm thật nhanh" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| e3 | chữ "thìa sắt" (label, 48px, #FFFFFF) | 58,52,26,4.2 | fade @0.2 0.3s |  |  |

### S03-02 — Gỗ dẫn nhiệt kém hơn rất nhiều, hơi ấm ở yên trên da, nên đũa thấy bình thường.

**S03-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Gỗ: hơi ấm ở yên

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-GO-DAN | 0,0,100,100 |  |  |  |
| e2 | chữ "gỗ: hơi / ấm ở yên" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| e3 | chữ "đũa gỗ" (label, 48px, #FFFFFF) | 58,52,24,4.2 | fade @0.2 0.3s |  |  |

### S03-03 — Ngược lại, khi phơi ngoài nắng gắt, thìa sắt lại nóng hơn đũa nhiều.

**S03-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Nắng gắt thì ngược lại

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NANG-NONG | 0,0,100,100 |  |  |  |
| e3 | chữ "nắng gắt: / thìa nóng hơn" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| e7 | A-KHI-DOC-SACH | 60,62,20,11.25 | pop @0.2 0.4s |  |  |

*Ghi chú:* Khỉ đọc sách (phản ứng 2).

## S04 · Kết

### S04-01 — Thử cầm thìa và đũa cùng lúc xem, tay bạn có bị lừa không? Bình luận cho Khỉ nhé!

**S04-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Thử cầm thìa và đũa

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-BAN-AN | 0,0,100,100 |  |  |  |
| e7 | chữ "tay bạn có / bị lừa không?" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| e6 | A-BINH-LUAN | 36,58,44,13.92 | pop @0.15 0.4s |  |  |
| e9 | chữ "bị lừa!" (label, 64px, #FFC907) | 39,61,38,6 | fade @0.2 0.3s |  |  |
| ⭐ e8 | A-KHI-VUI | 8,44,22,12.38 | pop @0.4 0.4s |  |  |

🔊 pop ← e8.enter

*Ghi chú:* Khỉ vui (phản ứng 3).

### S04-02 — Tập sau: vì sao bạn không thể tự cù lét chính mình.

**S04-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Hứa tập sau: tự cù lét

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "tập sau: / tự cù lét?" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| ⭐ e2 | A-LONG-VU | 7,22,76,49.88 | scale_in @0 0.5s |  |  |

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
