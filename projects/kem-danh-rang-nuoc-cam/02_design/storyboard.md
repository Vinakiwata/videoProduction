# Storyboard — Đánh răng xong uống nước cam thấy đắng

> Sinh tự động từ `storyboard.yaml` bằng `python -m vp design view`. Ảnh phác thảo: `storyboard.png`, `frames/`.

- **Bảng màu:** #0078E0, #FFC907, #FFFFFF, #5E270E, #FD8305, #669F2D, #0B3D91
- **Font:** Be Vietnam Pro / Be Vietnam Pro
- **Phong cách:** Minh hoạ phẳng có khối (chuyển màu giữa các màu đã duyệt, đổ sáng), nét tròn. Đồ thật vẽ giống thật, cốc thuỷ tinh nước cam có lát cam, bàn chải có bọt kem trắng, tuýp kem không nhãn hiệu, nửa quả bưởi hồng. Cách dẫn hình tập này là bồn rửa mặt buổi sáng (gạch men xanh nhạt, gương, kệ đá) cho đồ thật, và nền xanh đậm cho bề mặt lưỡi phóng to (nụ vị giác như củ hành, tế bào ngọt màu cam, tế bào đắng màu xanh lá) cùng cân hai đĩa ngọt và đắng. Khung đầu đang chuyển động (bọt bay, cốc nước cam nhăn mặt) và chữ đọc được khi tắt tiếng. Chỉ màu scene_palette; chữ là phần tử chữ thật trên tấm nền; nhãn loạt 'Vị giác kỳ lạ

## Thư viện asset

| Mã | Loại | Mô tả | Màu |
|---|---|---|---|
| A-MO | scene | Bồn rửa mặt buổi sáng; cốc nước cam có lát cam nhăn mặt, bàn chải còn bọt kem trắng, bọt bay lên | #0A2A66, #1F7FC4, #3FA7E0, #8AA6CF, #B4B4BC, #E0362B, #F2D49B, #FF7A2F, #FFFFFF |
| A-BOT | scene | Bồn rửa mặt; chùm bọt kem đánh răng phóng to, nhiều hạt bọt nhỏ bay | #3FA7E0, #8AA6CF, #B4B4BC, #FFFFFF |
| A-HOI | scene | Nền tối; cái lưỡi đỏ cam nhìn từ trên có bọt kem, dấu hỏi cam | #0A2A66, #145A9E, #8AA6CF, #A8231B, #E0362B, #F2D49B, #FF7A2F, #FFFFFF |
| A-NUM | scene | Nền tối; cái lưỡi và hai núm vặn, núm ngọt màu cam vặn nhỏ, núm đắng màu xanh vặn to | #0A2A66, #145A9E, #5AA84C, #5E5E66, #8AA6CF, #A8231B, #E0362B, #F2D49B, #FF7A2F, #FFFFFF |
| A-NU | scene | Nền tối; bề mặt lưỡi phóng to, ba nụ vị giác như củ hành, bên trong nhiều tế bào màu khác nhau | #0A2A66, #145A9E, #3FA7E0, #5AA84C, #8AA6CF, #E0362B, #E3BC78, #FF7A2F, #FFFFFF |
| A-TB-NGOT | scene | Nền tối; tế bào vị ngọt màu cam bị hạt bọt bám, mờ đi | #0A2A66, #145A9E, #8AA6CF, #FF7A2F, #FFFFFF |
| A-LOP-DEM | scene | Nền tối; tế bào vị đắng xanh lá, lớp màng kem mỏng phía trên bị bọt cuốn đi | #0A2A66, #145A9E, #5AA84C, #8AA6CF, #F2D49B, #FFFFFF |
| A-DANG | scene | Nền tối; tế bào vị đắng xanh lá sáng rực, giọt nước cam rơi xuống | #0A2A66, #145A9E, #5AA84C, #7CC36A, #8AA6CF, #FF7A2F, #FFFFFF |
| A-NHAN | scene | Bồn rửa mặt; mặt người hoạt hình to nhăn nhó lè lưỡi, dấu hỏi cam | #0A2A66, #3FA7E0, #5AA84C, #8AA6CF, #A8231B, #B4B4BC, #F2D49B, #FF7A2F, #FFFFFF |
| A-NAO | scene | Nền tối; bộ não màu kem, bên trái cục đường trắng có tia năng lượng cam, bên phải chai thuốc độc xanh có đầu lâu trắng | #0A2A66, #145A9E, #3E9B4F, #8AA6CF, #8C8C94, #B4B4BC, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-CAN-DE | scene | Nền tối; cân hai đĩa, khối ngọt cam to nặng hạ xuống, khối đắng xanh nhỏ nâng lên | #0A2A66, #145A9E, #5AA84C, #5E5E66, #8AA6CF, #8C8C94, #B4B4BC, #FF7A2F |
| A-CAN-LAT | scene | Nền tối; cân lật ngược, khối đắng xanh to hạ xuống, khối ngọt cam nhỏ nâng lên | #0A2A66, #145A9E, #5AA84C, #5E5E66, #8AA6CF, #8C8C94, #B4B4BC, #FF7A2F |
| A-COC-TN | scene | Nền tối; cốc thí nghiệm có nước và bọt, đồng hồ kim quay một phút | #0A2A66, #145A9E, #5E5E66, #8AA6CF, #E0362B, #FFFFFF |
| A-HAI-COC | scene | Nền tối; cốc nước đường mũi tên trắng chỉ xuống, cốc nước cam có chấm xanh mũi tên xanh chỉ lên | #0A2A66, #145A9E, #5AA84C, #7CC36A, #8AA6CF, #B4B4BC, #E0362B, #F2D49B, #FF7A2F, #FFFFFF |
| A-BUOI | scene | Bồn rửa mặt; nửa quả bưởi hồng, cốc nước cam nhỏ, đồng hồ cát | #3FA7E0, #8A5A2B, #8AA6CF, #B4B4BC, #E0362B, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-DONG-HO | scene | Bồn rửa mặt; đồng hồ treo tường kim quay, cốc nước cam, bàn chải chưa có kem | #0A2A66, #1F7FC4, #3FA7E0, #5E5E66, #8AA6CF, #B4B4BC, #E0362B, #F2D49B, #FF7A2F, #FFFFFF |
| A-RANG | scene | Nền tối; chiếc răng trắng có lớp men sáng, khiên xanh có dấu tích | #0A2A66, #145A9E, #5AA84C, #8AA6CF, #FFFFFF |
| A-TUYP | scene | Bồn rửa mặt; tuýp kem đánh răng trắng không nhãn hiệu, ba hạt bọt bị gạch chéo đỏ | #3FA7E0, #8AA6CF, #B4B4BC, #E0362B, #FFFFFF |
| A-NGAT | scene | Ngắt nghỉ: cốc nước cam lấp lánh trên kệ | #3FA7E0, #8AA6CF, #B4B4BC, #E0362B, #F2D49B, #FF7A2F, #FFFFFF |
| A-BAC-HA | scene | Teaser: hai viên kẹo bạc hà trắng sọc xanh, bông tuyết trắng xoay, dấu hỏi trắng | #0A2A66, #145A9E, #5AA84C, #7CC36A, #8AA6CF, #FFFFFF |
| A-NUT-THEO-DOI | ui | Nút bo tròn vàng chữ "THEO DÕI" màu tối, tự thiết kế | #5E270E, #FFC907 |
| A-KHI-THAM-HOI | mascot | Khỉ thắc mắc — sao đổi được vị? | #FFC907, #5E270E, #FD8305 |
| A-KHI-NGAC-NHIEN | mascot | Khỉ ngạc nhiên — sao khó chịu đến vậy? | #FFC907, #5E270E, #FD8305 |
| A-KHI-DOC-SACH | mascot | Khỉ đọc sách — kết quả thí nghiệm | #FFC907, #5E270E, #FD8305 |
| A-KHI-LOGO | mascot | Logo tròn Khỉ Khám Phá — cảnh kết | #FFC907, #5E270E, #0078E0, #669F2D |

## S01 · Mở đầu

### S01-01 — Đánh răng xong uống nước cam, bạn thấy đắng ngắt? Nước cam không hề hỏng.

**S01-01-a** · span [0, 1] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Đảo ngược ngay khung 0, đọc được khi tắt tiếng: nước cam hoá đắng sau khi đánh răng, không phải hỏng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-MO | 0,0,100,100 |  |  |  |
| e2 | chữ "nước cam / hoá đắng?" (label, 80px, #FFC907) | 7,12,76,12 |  |  |  |
| e9 | chữ "Vị giác kỳ lạ #8" (label, 48px, #FFFFFF) | 7,25.5,60,4.2 |  |  |  |

🔊 pop ← e0.enter

*Ghi chú:* Khung móc kiêm ảnh đại diện, ĐANG CHUYỂN ĐỘNG từ khung đầu (bọt bay, cốc rung, máy quay phóng); chữ 80 px nói trọn ý khi tắt tiếng; nhãn loạt.

### S01-02 — Thủ phạm là chất tạo bọt trong kem đánh răng.

**S01-02-a** · span [0, 1] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Thủ phạm là chất tạo bọt

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BOT | 0,0,100,100 |  |  |  |
| e2 | chữ "chất / tạo bọt" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S01-03 — Nhưng một chất làm sạch thì sao lại đổi được vị?

**S01-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Câu hỏi: chất làm sạch sao đổi được vị; Khỉ thắc mắc

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HOI | 0,0,100,100 |  |  |  |
| e2 | chữ "sao đổi vị?" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| e7 | A-KHI-THAM-HOI | 62,26,22,12.38 | pop @0.2 0.4s |  |  |

🔊 pop ← e7.enter

### S01-04 — Vì nó vừa làm lưỡi kém ngọt đi, vừa làm vị đắng gắt lên.

**S01-04-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Trả lời sớm: ngọt giảm, đắng tăng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NUM | 0,0,100,100 |  |  |  |
| e2 | chữ "ngọt giảm, / đắng tăng" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

## S02 · Trên lưỡi

### S02-01 — Lưỡi bạn có khoảng mười nghìn nụ vị giác, mỗi nụ có những tế bào nhận từng vị.

**S02-01-a** · span [0, 1] · vào: `zoom_through` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Mười nghìn nụ vị giác

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NU | 0,0,100,100 |  |  |  |
| e2 | chữ "mười nghìn / nụ vị giác" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S02-02 — Chất tạo bọt tên là SLS, một loại xà phòng. Nó làm tế bào nhận vị ngọt kém nhạy đi một lúc.

**S02-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* SLS làm tế bào ngọt kém nhạy

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-TB-NGOT | 0,0,100,100 |  |  |  |
| e2 | chữ "tế bào ngọt / kém nhạy" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S02-03 — Nó còn rửa trôi một lớp chất béo mỏng trên lưỡi, lớp vốn giúp làm dịu vị đắng.

**S02-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Rửa trôi lớp đệm làm dịu vị đắng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-LOP-DEM | 0,0,100,100 |  |  |  |
| e2 | chữ "rửa trôi / lớp đệm" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S02-04 — Mất lớp đệm ấy, chút đắng có sẵn trong nước cam bỗng gắt lên.

**S02-04-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Vị đắng gắt lên

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-DANG | 0,0,100,100 |  |  |  |
| e2 | chữ "đắng / gắt lên" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

## S03 · Vì sao đắng khó chịu

### S03-01 — Nhưng vì sao chỉ một chút đắng lại khó chịu đến vậy?

**S03-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Câu móc giữa video: sao khó chịu đến vậy; Khỉ ngạc nhiên

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NHAN | 0,0,100,100 |  |  |  |
| e2 | chữ "khó chịu thế?" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| e7 | A-KHI-NGAC-NHIEN | 8,58,22,12.38 | pop @0.2 0.4s |  |  |

🔊 pop ← e7.enter

### S03-02 — Vì não ta tiến hoá để thích vị ngọt, nguồn năng lượng, và ghét vị đắng, dấu hiệu của chất độc.

**S03-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Tiến hoá: thích ngọt, ghét đắng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NAO | 0,0,100,100 |  |  |  |
| e2 | chữ "thích ngọt, / ghét đắng" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S03-03 — Ngày thường, vị ngọt trong nước cam đè vị đắng xuống, nên bạn không nhận ra.

**S03-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Ngày thường ngọt đè đắng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-CAN-DE | 0,0,100,100 |  |  |  |
| e2 | chữ "ngọt đè / đắng" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S03-04 — Kem đánh răng lật ngược thế cân: ngọt yếu đi, đắng mạnh lên.

**S03-04-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Kem đánh răng lật thế cân

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-CAN-LAT | 0,0,100,100 |  |  |  |
| e2 | chữ "cân bị / lật ngược" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

## S04 · Thí nghiệm

### S04-01 — Trong một thí nghiệm, người ta ngậm nước pha chất tạo bọt chừng một phút.

**S04-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Thí nghiệm ngậm một phút

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-COC-TN | 0,0,100,100 |  |  |  |
| e2 | chữ "ngậm / một phút" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S04-02 — Sau đó, nước đường kém ngọt hẳn, còn axit có trong cam lại đắng hơn.

**S04-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Kết quả: đường kém ngọt, axit đắng hơn; Khỉ đọc sách

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HAI-COC | 0,0,100,100 |  |  |  |
| e2 | chữ "đường kém ngọt, / axit đắng hơn" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| e7 | A-KHI-DOC-SACH | 60,40,22,12.38 | pop @0.2 0.4s |  |  |

### S04-03 — Nước bưởi cũng bị y như vậy. May là hiệu ứng chỉ tạm thời, một lúc sau lưỡi lại bình thường.

**S04-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Bưởi cũng vậy, chỉ tạm thời

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BUOI | 0,0,100,100 |  |  |  |
| e2 | chữ "bưởi cũng vậy, / chỉ tạm thời" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

🔊 pop ← e2.enter

## S05 · Mẹo và tập sau

### S05-01 — Mẹo: uống nước cam trước, chờ khoảng một giờ rồi mới đánh răng.

**S05-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Mẹo: uống trước, chờ một giờ

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-DONG-HO | 0,0,100,100 |  |  |  |
| e2 | chữ "uống trước, / chờ một giờ" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S05-02 — Vừa không bị đắng, vừa không chải axit vào men răng đang mềm.

**S05-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Lý do: bảo vệ men răng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-RANG | 0,0,100,100 |  |  |  |
| e2 | chữ "bảo vệ / men răng" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S05-03 — Hoặc chọn kem đánh răng không có SLS.

**S05-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Hoặc kem không SLS

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-TUYP | 0,0,100,100 |  |  |  |
| e2 | chữ "không SLS" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |

### S05-04 — *(im lặng)*

**S05-04-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Khoảng ngắt 1 giây trước giới thiệu tập sau

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NGAT | 0,0,100,100 |  |  |  |

### S05-05 — Tập sau: có thứ làm não tin là lạnh mà không hề lạnh.

**S05-05-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Nối tập sau: lạnh mà không lạnh

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BAC-HA | 0,0,100,100 |  |  |  |
| e2 | chữ "lạnh mà / không lạnh?" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S05-06 — Theo dõi Khỉ Khám Phá để không lỡ tập sau nhé!

**S05-06-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0078E0
*Mục đích:* Theo dõi để không lỡ tập sau

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e4 | A-KHI-LOGO | 17,13,50,28.1 | scale_in @0 0.4s |  |  |
| e3 | chữ "Cảm ơn bạn / đã xem!" (title, 96px, #FFC907) | 7,44,76,14.5 | fade @0 0.3s |  |  |
| ⭐ e1 | A-NUT-THEO-DOI | 19,62,46,9 | pop @0.25 0.4s | pulse |  |

🔊 click ← e1.enter
