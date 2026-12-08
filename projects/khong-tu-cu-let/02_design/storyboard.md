# Storyboard — Bạn không thể tự cù lét chính mình

> Sinh tự động từ `storyboard.yaml` bằng `python -m vp design view`. Ảnh phác thảo: `storyboard.png`, `frames/`.

- **Bảng màu:** #0078E0, #FFC907, #FFFFFF, #5E270E, #FD8305, #669F2D, #0B3D91
- **Font:** Be Vietnam Pro / Be Vietnam Pro
- **Phong cách:** Minh hoạ phẳng (flat), nét tròn, bóng đổ nhẹ. Cảnh màu tự nhiên — khung 0 là cận một bàn tay hoạt hình (tay áo cam) với chiếc lông vũ trắng lớn quét qua lòng bàn tay; phòng khách sofa xanh, bạn nhỏ áo cam tự cù bằng lông vũ mặt tỉnh bơ; bạn áo xanh lá cù thì bạn nhỏ cười; phòng thí nghiệm có cánh tay rô bốt xám cù lòng bàn tay bằng miếng xốp vàng; sơ đồ (não có tiểu não vàng, tín hiệu lớn thành nhỏ, đồng hồ 0,2 giây và cột nhột tăng dần, lưỡi bị gạch cho tập sau) dùng bảng màu Khỉ Khám Phá trên nền xanh đậm

## Thư viện asset

| Mã | Loại | Mô tả | Màu |
|---|---|---|---|
| A-LONG-TAY | scene | Cận cảnh: một bàn tay hoạt hình (ngón thon, tay áo cam) mở trên nền xanh sofa, chiếc lông vũ trắng lớn quét qua lòng bàn tay | #0A2A66, #145A9E, #1F7FC4, #8C8C94, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-SOFA-TU | scene | Phòng khách tường xanh nhạt, tranh treo tường, sofa xanh: bạn nhỏ áo cam ngồi tự cù cổ mình bằng lông vũ, mặt tỉnh bơ | #0A2A66, #145A9E, #1F7FC4, #5AA84C, #6B4A2E, #7CC36A, #8A5A2B, #8AA6CF, #8C8C94, #E3BC78, #F2D49B, #FF7A2F, #FFC907, #FFFFFF |
| A-SOFA-BAN | scene | Cùng sofa: bạn áo xanh lá vươn tay cù bạn nhỏ bằng lông vũ, bạn nhỏ cười há miệng, nét cười bay quanh đầu | #0A2A66, #145A9E, #1F7FC4, #5AA84C, #6B4A2E, #7CC36A, #8A5A2B, #8AA6CF, #8C8C94, #E3BC78, #F2D49B, #FF7A2F, #FFC907, #FFFFFF |
| A-ROBOT | scene | Phòng thí nghiệm: cánh tay rô bốt xám trên đế, đầu cầm miếng xốp vàng chạm lòng bàn tay một bàn tay hoạt hình (tay áo cam) đặt trên bàn | #0A2A66, #3FA7E0, #5AA84C, #8A5A2B, #8AA6CF, #8C8C94, #B4B4BC, #E3BC78, #F2D49B, #FF7A2F, #FFC907 |
| A-TIEU-NAO | diagram | Sơ đồ cao: não nhìn nghiêng, tiểu não phía sau dưới tô vàng; bong bóng suy nghĩ có dấu hỏi | #0078E0, #FD8305, #FFC907, #FFFFFF |
| A-TIN-HIEU | diagram | Sơ đồ cao: sóng tín hiệu cam lớn ở trên, mũi tên trắng chỉ xuống, sóng vàng nhỏ ở dưới (cảm giác bị làm nhẹ) | #FD8305, #FFC907, #FFFFFF |
| A-DONG-HO | diagram | Sơ đồ cao: đồng hồ bấm giờ có cung vàng nhỏ (0,2 giây); ba cột nhột tăng dần, cột cao nhất vàng | #0B3D91, #FFC907, #FFFFFF |
| A-LUOI | diagram | Sơ đồ cao: chiếc lưỡi cam chia vùng nét đứt, gạch chéo trắng (bản đồ vị giác sai) | #5E270E, #FD8305, #FFFFFF |
| A-BINH-LUAN | icon | Bong bóng bình luận trắng, trái tim cam nhấp nháy; chữ là phần tử chữ thật đặt lên | #FD8305, #FFFFFF |
| A-NUT-THEO-DOI | ui | Nút bo tròn vàng chữ "THEO DÕI" màu tối, tự thiết kế | #5E270E, #FFC907 |
| A-KHI-NGAC-NHIEN | mascot | Khỉ ngạc nhiên — tự cù không thấy nhột | #FFC907, #5E270E, #FD8305 |
| A-KHI-DOC-SACH | mascot | Khỉ đọc sách — não lọc bớt | #FFC907, #5E270E, #FD8305 |
| A-KHI-VUI | mascot | Khỉ vui — mời thử và bình luận | #FFC907, #5E270E, #FD8305 |
| A-KHI-LOGO | mascot | Logo tròn Khỉ Khám Phá — cảnh kết | #FFC907, #5E270E, #0078E0, #669F2D |

## S01 · Móc

### S01-01 — Bạn không thể tự cù lét chính mình.

**S01-01-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Thách thức: không tự cù lét được

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-LONG-TAY | 0,0,100,100 |  |  |  |
| e2 | chữ "không tự / cù lét được!" (label, 80px, #FFC907) | 7,12,76,12 |  |  |  |
| e9 | chữ "Não bạn đang lừa bạn #3" (label, 48px, #FFFFFF) | 7,25.5,72,4.2 |  |  |  |

🔊 whoosh nhẹ ← e0.enter

*Ghi chú:* Khung móc kiêm ảnh đại diện: cận bàn tay + lông vũ lớn (vật gây tò mò ≥ 40% khung), chữ móc 4 từ 80 px, nhãn loạt.

### S01-02 — Thử ngay đi: tự cù vào lòng bàn tay, chẳng thấy nhột gì cả.

**S01-02-a** · span [0, 0.55] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Mời thử ngay

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SOFA-TU | 0,0,100,100 |  |  |  |
| e2 | chữ "thử ngay: / cù lòng bàn tay" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

**S01-02-b** · span [0.55, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Chẳng thấy nhột

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-LONG-TAY | 0,0,100,100 |  |  |  |
| e2 | chữ "thử ngay: / cù lòng bàn tay" (label, 72px, #FFC907) | 7,12,76,10.5 |  |  |  |
| ⭐ e7 | A-KHI-NGAC-NHIEN | 58,36,24,13.5 | pop @0.05 0.4s |  |  |

🔊 pop ← e7.enter

*Ghi chú:* Khỉ ngạc nhiên (phản ứng 1).

## S02 · Não đoán trước

### S02-01 — Mỗi khi bạn cử động, tiểu não ở phía sau đầu đoán trước cảm giác sắp tới.

**S02-01-a** · span [0, 0.5] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Mỗi khi cử động

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SOFA-TU | 0,0,100,100 |  |  |  |
| e2 | chữ "tiểu não / đoán trước" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

**S02-01-b** · span [0.5, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Tiểu não đoán trước

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "tiểu não / đoán trước" (label, 72px, #FFC907) | 7,12,76,10.5 |  |  |  |
| ⭐ e2 | A-TIEU-NAO | 7,22,76,49.88 | scale_in @0 0.5s |  |  |
| e4 | chữ "tiểu não" (label, 48px, #FFC907) | 51.6,64.8,26,4.2 | fade @0 0.3s |  |  |

### S02-02 — Nó báo cho vùng cảm giác bớt phản ứng, nên cú cù của chính bạn bị làm nhẹ đi.

**S02-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Cảm giác bị làm nhẹ

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "cú cù của bạn / bị làm nhẹ" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| ⭐ e2 | A-TIN-HIEU | 7,22,76,49.88 | scale_in @0 0.5s |  |  |

### S02-03 — Người khác cù thì não không đoán được, cảm giác ập tới nguyên vẹn.

**S02-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Người khác cù thì nhột thật

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SOFA-BAN | 0,0,100,100 |  |  |  |
| e2 | chữ "người khác cù: / nhột thật!" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

## S03 · Thí nghiệm rô bốt

### S03-01 — Các nhà khoa học cho người tự cù mình qua một cánh tay rô bốt.

**S03-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Móc giữa bài: rô bốt cù thì sao?

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-ROBOT | 0,0,100,100 |  |  |  |
| e2 | chữ "rô bốt cù / thì sao?" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

*Ghi chú:* Móc giữa bài: đặt câu hỏi, câu trả lời ở khung sau.

### S03-02 — Khi rô bốt làm chậm chỉ một phần năm giây, cảm giác nhột quay trở lại.

**S03-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Chậm 0,2 giây: nhột trở lại

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "chậm 0,2 giây: / nhột trở lại!" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| ⭐ e2 | A-DONG-HO | 7,22,76,49.88 | scale_in @0 0.5s |  |  |

### S03-03 — Nhờ bộ lọc này, não không bị phân tâm bởi những đụng chạm do chính bạn gây ra.

**S03-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Não lọc bớt đụng chạm của chính bạn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SOFA-TU | 0,0,100,100 |  |  |  |
| e3 | chữ "não lọc bớt / đụng chạm" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| e7 | A-KHI-DOC-SACH | 8,52,20,11.25 | pop @0.2 0.4s |  |  |

*Ghi chú:* Khỉ đọc sách (phản ứng 2).

## S04 · Kết

### S04-01 — Bạn có tự cù được mình không? Thử rồi bình luận cho Khỉ nhé!

**S04-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Thử và bình luận

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-LONG-TAY | 0,0,100,100 |  |  |  |
| e7 | chữ "bạn tự cù / được không?" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| e6 | A-BINH-LUAN | 36,42,44,13.92 | pop @0.15 0.4s |  |  |
| e9 | chữ "được!" (label, 64px, #FFC907) | 39,45,38,6 | fade @0.2 0.3s |  |  |
| ⭐ e8 | A-KHI-VUI | 8,44,22,12.38 | pop @0.4 0.4s |  |  |

🔊 pop ← e8.enter

*Ghi chú:* Khỉ vui (phản ứng 3).

### S04-02 — Tập sau: bản đồ vị giác học ở trường là sai.

**S04-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Hứa tập sau: bản đồ vị giác

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "tập sau: / vị giác?" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| ⭐ e2 | A-LUOI | 7,22,76,49.88 | scale_in @0 0.5s |  |  |

### S04-03 — Theo dõi Khỉ Khám Phá để cùng khám phá thêm nhiều điều thú vị nhé!

**S04-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0078E0
*Mục đích:* Cảm ơn người xem và mời theo dõi kênh

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e4 | A-KHI-LOGO | 17,13,50,28.1 | scale_in @0 0.4s |  |  |
| e3 | chữ "Cảm ơn bạn / đã xem!" (title, 96px, #FFC907) | 7,44,76,14.5 | fade @0 0.3s |  |  |
| ⭐ e1 | A-NUT-THEO-DOI | 19,62,46,9 | pop @0.25 0.4s | pulse |  |

🔊 click ← e1.enter
