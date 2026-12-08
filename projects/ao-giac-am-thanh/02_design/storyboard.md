# Storyboard — Não bạn sẽ nghe thấy một câu không hề có thật

> Sinh tự động từ `storyboard.yaml` bằng `python -m vp design view`. Ảnh phác thảo: `storyboard.png`, `frames/`.

- **Bảng màu:** #0078E0, #FFC907, #FFFFFF, #5E270E, #FD8305, #669F2D, #0B3D91
- **Font:** Be Vietnam Pro / Be Vietnam Pro
- **Phong cách:** Minh hoạ phẳng (flat), nét tròn, bóng đổ nhẹ. Cảnh phòng ngủ buổi tối màu tự nhiên — bạn nhỏ hoạt hình đeo tai nghe cam ngồi trên giường cầm điện thoại có sóng âm, cảnh gần hai tay giữ tai nghe, cảnh bịt tai có vòng sáng; sơ đồ (loa bật tiếng, cột sóng âm nhảy, hai dải sóng y nguyên, sóng rõ → chỉ còn nhịp, bộ não có ô trống được lấp, dấu tích) dùng bảng màu Khỉ Khám Phá trên nền xanh đậm

## Thư viện asset

| Mã | Loại | Mô tả | Màu |
|---|---|---|---|
| A-PHONG | scene | Phòng ngủ buổi tối: tường xanh, kệ sách, cửa sổ trăng sao, giường gỗ chăn xanh; bạn nhỏ tóc búi hai bên, áo cam, đeo tai nghe cam vòng xanh đậm, cầm điện thoại có sóng âm, miệng hé tò mò; gợn sóng âm trắng chạy từ điện thoại lên tai nghe | #0A2A66, #145A9E, #1F7FC4, #2F7A3A, #5AA84C, #5B7DB1, #6B4A2E, #8A5A2B, #E3BC78, #F2D49B, #FF7A2F, #FFC907, #FFFFFF |
| A-PHONG-GAN | scene | Cảnh gần trong cùng phòng (nền tối hơn): đầu và vai bạn nhỏ chiếm giữa khung, hai tay giữ tai nghe, mắt mở to chăm chú; nốt nhạc trắng nhún quanh | #0A2A66, #145A9E, #1F7FC4, #2F7A3A, #5AA84C, #5B7DB1, #6B4A2E, #8A5A2B, #E3BC78, #F2D49B, #FF7A2F, #FFC907, #FFFFFF |
| A-BIT-TAI | scene | Cùng phòng ngủ: bạn nhỏ hai tay ôm tai nghe, miệng mở ngạc nhiên; ba vòng nét đứt vàng–cam quanh đầu nhấp nháy (não tự thêm chữ) | #0A2A66, #145A9E, #1F7FC4, #2F7A3A, #5AA84C, #5B7DB1, #6B4A2E, #8A5A2B, #E3BC78, #F2D49B, #FF7A2F, #FFC907, #FFFFFF |
| A-LOA | icon | Biểu tượng loa vàng trên đĩa tròn xanh đậm, ba vòng sóng trắng nhấp nháy (bật tiếng lên) | #0B3D91, #FFC907, #FFFFFF |
| A-SONG-NHAY | icon | Bảng bo tròn xanh đậm có 9 cột sóng âm vàng/trắng nhảy lên xuống lệch nhịp (đang phát đoạn âm) | #0B3D91, #FFC907, #FFFFFF |
| A-HAI-DAI | diagram | Sơ đồ cao (viewBox 600×700): hai dải sóng nhiễu trắng giống hệt nhau trên–dưới, dấu bằng vàng ở giữa; chấm vàng chạy dọc cả hai dải như đầu phát; nhãn 'lượt 1', 'lượt 2' là chữ thật đặt ngoài hình | #FFC907, #FFFFFF |
| A-DAU-TICH | icon | Dấu tích xanh lá trên đĩa trắng, nhún (câu thật) | #669F2D, #FFFFFF |
| A-LOC | diagram | Sơ đồ cao (viewBox 600×700): trên là sóng giọng rõ màu trắng dao động dày trong 5 cụm âm tiết; mũi tên vàng xuống; dưới là dải nhiễu xanh dương chỉ còn hình 5 cụm, đường bao vàng vẽ theo nhịp | #0078E0, #FFC907, #FFFFFF |
| A-NAO-LAP | diagram | Sơ đồ cao (viewBox 600×700): bộ não trắng nếp xanh có ba ô trống viền nét đứt; ba ô chữ vàng có mũi tên bay lên lấp vào ô trống, nhún lên xuống | #0078E0, #0B3D91, #FFC907, #FFFFFF |
| A-BINH-LUAN | icon | Bong bóng bình luận trắng lớn, trái tim cam ở góc nhấp nháy; chữ 'trời đẹp hay tôi mệt?' là phần tử chữ thật đặt lên bong bóng | #FD8305, #FFFFFF |
| A-NUT-THEO-DOI | ui | Nút bo tròn lớn màu vàng, chữ "THEO DÕI" màu tối đậm ở giữa, tự thiết kế — không dùng logo nền tảng nào | #5E270E, #FFC907 |
| A-KHI-THAC-MAC | mascot | Khỉ thắc mắc — thử thách 'bạn nghe ra chữ gì?' | #FFC907, #5E270E, #FD8305 |
| A-KHI-NGAC-NHIEN | mascot | Khỉ ôm má ngạc nhiên — não tự thêm chữ 'tôi mệt' | #FFC907, #5E270E, #FD8305 |
| A-KHI-VUI | mascot | Khỉ reo vui — mời bình luận câu mình nghe ra | #FFC907, #5E270E, #FD8305 |
| A-KHI-LOGO | mascot | Logo tròn Khỉ Khám Phá — cảnh kết | #FFC907, #5E270E, #0078E0, #669F2D |

## S01 · Móc và thử thách

### S01-01 — Não bạn sẽ nghe thấy một câu không hề có thật.

**S01-01-a** · span [0, 0.45] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Lời hứa: não bạn sẽ nghe ra một câu không có thật

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-PHONG | 0,0,100,100 |  |  |  |
| e2 | chữ "não bạn sẽ nghe ra / câu không có thật" (label, 72px, #FFC907) | 7,12,76,10.5 |  |  |  |

🔊 whoosh nhẹ ← e0.enter

*Ghi chú:* Khung móc kiêm ảnh đại diện: lời vào từ 0 s; gợn sóng âm chạy từ điện thoại lên tai, bạn nhỏ nhún — hiện sẵn ở khung 0.

**S01-01-b** · span [0.45, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Cận cảnh người nghe

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-PHONG-GAN | 0,0,100,100 |  |  |  |
| e2 | chữ "não bạn sẽ nghe ra / câu không có thật" (label, 72px, #FFC907) | 7,12,76,10.5 |  |  |  |

*Ghi chú:* Cắt cứng vào cảnh gần ở giữa câu (đổi hình ≤ 2 s).

### S01-02 — Bật tiếng lên rồi nghe đoạn này: bạn nghe ra chữ gì?

**S01-02-a** · span [0, 0.6] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Thử thách: bật tiếng lên

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-PHONG-GAN | 0,0,100,100 |  |  |  |
| ⭐ e3 | A-LOA | 58,26,26,14.63 | pop @0 0.4s |  |  |
| e2 | chữ "bật tiếng lên!" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |

**S01-02-b** · span [0.6, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Bạn nghe ra chữ gì?

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-PHONG-GAN | 0,0,100,100 |  |  |  |
| e2 | chữ "bật tiếng lên!" (label, 72px, #FFC907) | 7,12,76,6 |  |  |  |
| ⭐ e3 | chữ "?" (title, 200px, #FFC907) | 57,34,27,16 | pop @0 0.4s |  |  |
| e7 | A-KHI-THAC-MAC | 62,58,22,12.38 | pop @0.1 0.4s |  |  |

🔊 pop ← e7.enter

*Ghi chú:* Khỉ thắc mắc (phản ứng 1).

### S01-03 — *(im lặng)*

**S01-03-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Lượt nghe 1: đoạn âm khó hiểu

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-PHONG-GAN | 0,0,100,100 |  |  |  |
| e2 | chữ "lượt 1" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| e3 | chữ "?" (title, 200px, #FFC907) | 57,34,27,16 |  |  |  |
| ⭐ e6 | A-SONG-NHAY | 12,57,60,16.88 | pop @0 0.4s |  |  |

🔊 giọng nhiễu: S03-05 ← e6.enter

*Ghi chú:* Đoạn im: phát giọng nhiễu (SFX vocoded từ S03-05), không phụ đề.

## S02 · Đọc rồi nghe lại

### S02-01 — Giờ đọc dòng chữ này, rồi nghe lại.

**S02-01-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Đọc câu thật trước

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-PHONG | 0,0,100,100 |  |  |  |
| ⭐ e2 | chữ "Hôm nay / trời đẹp quá" (label, 80px, #FFC907) | 7,12,76,12.5 | pop @0.1 0.4s |  |  |

*Ghi chú:* Thẻ câu bật lên; giữ nguyên sang lượt nghe 2.

### S02-02 — *(im lặng)*

**S02-02-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Lượt nghe 2: biết chữ rồi thì nghe rõ

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-PHONG | 0,0,100,100 |  |  |  |
| e2 | chữ "Hôm nay / trời đẹp quá" (label, 80px, #FFC907) | 7,12,76,12.5 |  |  |  |
| ⭐ e6 | A-SONG-NHAY | 12,57,60,16.88 | pop @0 0.4s |  |  |
| e4 | chữ "lượt 2" (label, 48px, #FFC907) | 6.5,52,20,4.2 | fade @0 0.3s |  |  |

🔊 giọng nhiễu: S03-05 ← e6.enter

### S02-03 — Rõ hơn hẳn đúng không? Âm thanh vẫn y nguyên đấy.

**S02-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Âm thanh vẫn y nguyên

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "âm thanh y nguyên" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| ⭐ e2 | A-HAI-DAI | 7,22,76,49.88 | scale_in @0 0.5s |  |  |
| e4 | chữ "lượt 1" (label, 48px, #FFFFFF) | 35,24.9,20,4.2 | fade @0.1 0.3s |  |  |
| e5 | chữ "lượt 2" (label, 48px, #FFFFFF) | 35,64.8,20,4.2 | fade @0.3 0.3s |  |  |

## S03 · Cú lừa

### S03-01 — Còn bây giờ, đọc dòng này rồi nghe lần nữa.

**S03-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Đọc một câu khác

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-PHONG | 0,0,100,100 |  |  |  |
| ⭐ e2 | chữ "Hôm nay / tôi mệt quá" (label, 80px, #FFC907) | 7,12,76,12.5 | pop @0.1 0.4s |  |  |

### S03-02 — *(im lặng)*

**S03-02-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Lượt nghe 3: đọc câu khác rồi nghe

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-PHONG | 0,0,100,100 |  |  |  |
| e2 | chữ "Hôm nay / tôi mệt quá" (label, 80px, #FFC907) | 7,12,76,12.5 |  |  |  |
| ⭐ e6 | A-SONG-NHAY | 12,57,60,16.88 | pop @0 0.4s |  |  |
| e4 | chữ "lượt 3" (label, 48px, #FFC907) | 6.5,52,20,4.2 | fade @0 0.3s |  |  |

🔊 giọng nhiễu: S03-05 ← e6.enter

### S03-03 — Nếu bạn vừa nghe ra chữ tôi mệt, thì não bạn đã tự thêm vào.

**S03-03-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Não tự thêm chữ không có

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BIT-TAI | 0,0,100,100 |  | shimmer |  |
| e2 | chữ "não tự thêm vào" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| e7 | A-KHI-NGAC-NHIEN | 60,58,24,13.5 | pop @0.3 0.4s |  |  |

🔊 pop ← e7.enter

*Ghi chú:* Khỉ ngạc nhiên (phản ứng 2).

### S03-04 — Vì câu thật chỉ là:

**S03-04-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Câu thật chỉ là

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | chữ "câu thật:" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| ⭐ e3 | chữ "Hôm nay / trời đẹp quá" (label, 80px, #FFC907) | 7,24,76,12.5 | pop @0.2 0.4s |  |  |

### S03-05 — Hôm nay trời đẹp quá.

**S03-05-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Câu thật: Hôm nay trời đẹp quá

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | chữ "câu thật:" (label, 72px, #FFC907) | 7,12,76,6 |  |  |  |
| e3 | chữ "Hôm nay / trời đẹp quá" (label, 80px, #FFC907) | 7,24,76,12.5 |  |  |  |
| ⭐ e4 | A-DAU-TICH | 30,40,30,16.88 | pop @0 0.4s |  |  |

## S04 · Vì sao

### S04-01 — Đoạn âm này đã bị xoá gần hết chi tiết, chỉ còn nhịp và độ to.

**S04-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Đoạn âm chỉ còn nhịp và độ to

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "Hôm nay / trời đẹp quá" (label, 80px, #FFC907) | 7,24,76,12.5 |  |  |  |
| ⭐ e2 | A-LOC | 7,38,76,37.41 | fade @0 0.5s |  |  |
| e4 | chữ "chỉ còn nhịp" (label, 48px, #FFC907) | 47.5,57.2,36,4.2 | fade @0.35 0.3s |  |  |

### S04-02 — Não không chỉ nghe mà còn đoán, rồi lấy chữ bạn vừa đọc lấp vào chỗ trống.

**S04-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Não đoán và lấp chữ vừa đọc vào chỗ trống

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "não đoán, rồi / lấp chỗ trống" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| ⭐ e2 | A-NAO-LAP | 7,22,76,49.88 | scale_in @0 0.5s |  |  |

## S05 · Kết

### S05-01 — Lần cuối bạn nghe ra trời đẹp hay tôi mệt? Bình luận cho Khỉ nhé!

**S05-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Hỏi lại lượt nghe cuối: trời đẹp hay tôi mệt?

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-PHONG | 0,0,100,100 |  |  |  |
| e7 | chữ "lượt cuối, bạn nghe gì?" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| e6 | A-BINH-LUAN | 9,24,44,13.92 | pop @0.15 0.4s |  |  |
| e9 | chữ "trời đẹp / hay tôi mệt?" (label, 56px, #FFC907) | 11,25.3,38,8.4 | fade @0.2 0.3s |  |  |
| ⭐ e8 | A-KHI-VUI | 58,25,24,13.5 | pop @0.4 0.4s |  |  |

🔊 pop ← e8.enter

*Ghi chú:* Khỉ vui (phản ứng 3); câu hỏi kéo người xem nghe lại.

### S05-02 — Theo dõi Khỉ Khám Phá để cùng khám phá thêm nhiều điều thú vị nhé!

**S05-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0078E0
*Mục đích:* Cảm ơn người xem và mời theo dõi kênh

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e4 | A-KHI-LOGO | 17,13,50,28.1 | scale_in @0 0.4s |  |  |
| e3 | chữ "Cảm ơn bạn / đã xem!" (title, 96px, #FFC907) | 7,44,76,14.5 | fade @0 0.3s |  |  |
| ⭐ e1 | A-NUT-THEO-DOI | 19,62,46,9 | pop @0.25 0.4s | pulse |  |
| e5 | chữ "Giọng đọc tạo bằng AI" (label, 30px, #FFFFFF) | 7,96,76,2.6 | fade @0 0.3s |  |  |

🔊 click ← e1.enter
