# Storyboard — Con bọ trồng cây chuối để uống nước

> Sinh tự động từ `storyboard.yaml` bằng `python -m vp design view`. Ảnh phác thảo: `storyboard.png`, `frames/`.

- **Bảng màu:** #0078E0, #FFC907, #FFFFFF, #5E270E, #FD8305, #669F2D, #0B3D91
- **Font:** Be Vietnam Pro / Be Vietnam Pro
- **Phong cách:** Minh hoạ phẳng có khối (chuyển màu giữa các màu đã duyệt, đổ sáng), nét tròn. Bọ Namib vẽ ở bo.py (cánh cứng bầu dục đen bóng có rãnh, chân dài mảnh, râu; tư thế đứng và chổng ngược khoảng 23 độ). Một mạch hình liền, cồn cát trong sương, biển lạnh sinh sương, đêm bọ chui lên, chổng người, kính lúp phóng vào lưng thấy sương nhập giọt lăn vào miệng, buồng sương thí nghiệm, lưới đón sương trên núi. Khung đầu đang chuyển động (sương trôi, bọ nhún). Chỉ màu scene_palette; chữ là phần tử chữ thật trên tấm nền; nhãn loạt 'Động vật kỳ lạ

## Thư viện asset

| Mã | Loại | Mô tả | Màu |
|---|---|---|---|
| A-BO-CHONG | scene | Đỉnh cồn cát cam trong sương mù trắng trôi ngang; con bọ đen bóng chổng mông, lưng lấm tấm giọt sương | #0A2A66, #5B7DB1, #5E5E66, #6B4A2E, #8A5A2B, #8AA6CF, #B4B4BC, #E3BC78, #FF7A2F, #FFFFFF |
| A-SA-MAC | scene | Cồn cát dưới nắng gắt, ống đo mưa thuỷ tinh chỉ có một lớp nước mỏng dưới đáy | #0A2A66, #3FA7E0, #5B7DB1, #5E5E66, #6B4A2E, #8A5A2B, #8AA6CF, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-HOI-BO | scene | Con bọ đen to đứng trên cồn cát, dấu hỏi cam | #0A2A66, #5B7DB1, #5E5E66, #6B4A2E, #8A5A2B, #8AA6CF, #B4B4BC, #E3BC78, #FF7A2F, #FFFFFF |
| A-LUOI-NUI | scene | Sườn núi đá xám, hai tấm lưới trắng căng giữa cột, sương mù trôi qua | #0A2A66, #5B7DB1, #5E5E66, #6B4A2E, #6F879E, #8A5A2B, #8AA6CF, #8C8C94, #E3BC78, #FF7A2F, #FFFFFF |
| A-BIEN-SUONG | scene | Biển xanh lạnh (bông tuyết nhỏ) bên trái, cồn cát bên phải, sương trắng và vệt gió đẩy sương vào bờ | #0A2A66, #145A9E, #1F7FC4, #5B7DB1, #5E5E66, #6B4A2E, #8A5A2B, #8AA6CF, #E3BC78, #FF7A2F, #FFFFFF |
| A-LICH | scene | Tờ lịch tháng trên nền cồn cát: các ô nứt nẻ, chỉ một ô có giọt nước xanh | #0A2A66, #3FA7E0, #5B7DB1, #5E5E66, #6B4A2E, #8A5A2B, #8AA6CF, #E0362B, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-DEM-CHUI | scene | Đêm trăng trên cồn cát, ba con bọ chui lên từ hố cát | #0A2A66, #145A9E, #5E5E66, #6B4A2E, #8A5A2B, #B4B4BC, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-GIO | scene | Đêm trên cồn cát, khóm cỏ khô nghiêng, hai mũi tên gió ngược chiều nhau | #0A2A66, #145A9E, #3FA7E0, #5E5E66, #6B4A2E, #8A5A2B, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-LEN-DINH | scene | Đêm, hàng bọ bò nối nhau lên đỉnh cồn trong sương | #0A2A66, #145A9E, #5E5E66, #6B4A2E, #8A5A2B, #B4B4BC, #E3BC78, #FF7A2F, #FFFFFF |
| A-GOC-23 | scene | Con bọ chổng người trên đỉnh cồn, nét đứt và cung đo góc 23 độ, vệt gió mang sương thổi vào | #0A2A66, #5B7DB1, #5E5E66, #6B4A2E, #8A5A2B, #8AA6CF, #B4B4BC, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-KL-SUONG | scene | Kính lúp phóng vào lưng bọ đen có rãnh: hạt sương trắng li ti và những giọt xanh to dần | #0A2A66, #3FA7E0, #5B7DB1, #5E5E66, #6B4A2E, #8A5A2B, #8AA6CF, #B4B4BC, #E3BC78, #FF7A2F, #FFFFFF |
| A-KL-MIENG | scene | Kính lúp: giọt nước xanh trượt theo đường rãnh xuống miệng bọ | #0A2A66, #3FA7E0, #5B7DB1, #5E5E66, #6B4A2E, #8A5A2B, #8AA6CF, #8C8C94, #B4B4BC, #E3BC78, #FF7A2F, #FFFFFF |
| A-GIOT-TO | scene | Con bọ đứng cạnh một giọt nước xanh to bằng gần một phần ba thân | #0A2A66, #3FA7E0, #5B7DB1, #5E5E66, #6B4A2E, #8A5A2B, #8AA6CF, #B4B4BC, #E3BC78, #FF7A2F, #FFFFFF |
| A-20-LIT | scene | Dáng người xám đứng cạnh 20 chai nước một lít xếp 4 hàng | #0A2A66, #3FA7E0, #5B7DB1, #5E5E66, #6B4A2E, #8A5A2B, #8AA6CF, #E3BC78, #FF7A2F, #FFFFFF |
| A-BUONG | scene | Hộp kính có sương bên trong, bốn con bọ khác loài trên hai tầng, một con chổng người | #0A2A66, #5B7DB1, #5E5E66, #6B4A2E, #8A5A2B, #8AA6CF, #8C8C94, #B4B4BC, #E3BC78, #FF7A2F, #FFFFFF |
| A-BUONG-KQ | scene | Như hộp kính, có dấu tích xanh lá cạnh con bọ chổng người | #0A2A66, #5AA84C, #5B7DB1, #5E5E66, #6B4A2E, #8A5A2B, #8AA6CF, #8C8C94, #B4B4BC, #E3BC78, #FF7A2F, #FFFFFF |
| A-HAN | scene | Chia đôi: đồi trái nắng hạn chỉ một con bọ xám lẻ loi, đồi phải đàn bọ đen đông đúc | #0A2A66, #5B7DB1, #5E5E66, #6B4A2E, #8A5A2B, #8AA6CF, #B4B4BC, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-LUOI-MAROC | scene | Lưới đón sương trên núi, giọt nước nhỏ xuống máng, ống dẫn về bể nước xanh và hai ngôi nhà | #0A2A66, #3FA7E0, #5B7DB1, #5E5E66, #6B4A2E, #6F879E, #8A5A2B, #8AA6CF, #8C8C94, #B4B4BC, #E0362B, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-BO-LUOI | scene | Bên trái con bọ chổng người trên cồn cát, bên phải tấm lưới trên núi, cùng một làn sương | #0A2A66, #5B7DB1, #5E5E66, #6B4A2E, #6F879E, #8A5A2B, #8AA6CF, #8C8C94, #B4B4BC, #E3BC78, #FF7A2F, #FFFFFF |
| A-CA-NGUA | scene | Teaser: cá ngựa cam bụng tròn dưới nước xanh, bong bóng | #0A2A66, #145A9E, #F2D49B, #FF7A2F, #FFFFFF |
| A-NUT-THEO-DOI | ui | Nút bo tròn vàng chữ "THEO DÕI" màu tối, tự thiết kế | #5E270E, #FFC907 |
| A-KHI-THAM-HOI | mascot | Khỉ thắc mắc — nước từ đâu? | #FFC907, #5E270E, #FD8305 |
| A-KHI-NGAC-NHIEN | mascot | Khỉ ngạc nhiên — như uống 20 lít | #FFC907, #5E270E, #FD8305 |
| A-KHI-VUI | mascot | Khỉ vui — cả làng có nước | #FFC907, #5E270E, #FD8305 |
| A-KHI-LOGO | mascot | Logo tròn Khỉ Khám Phá — cảnh kết | #FFC907, #5E270E, #0078E0, #669F2D |

## S01 · Mở đầu

### S01-01 — Con bọ này trồng cây chuối để uống nước.

**S01-01-a** · span [0, 1] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Đảo ngược ngay khung 0: con bọ trồng cây chuối để uống nước

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BO-CHONG | 0,0,100,100 |  |  |  |
| e2 | chữ "trồng cây chuối / để uống nước?" (label, 80px, #FFC907) | 7,12,76,12 |  |  |  |
| e9 | chữ "Động vật kỳ lạ #16" (label, 48px, #FFFFFF) | 7,25.5,60,4.2 |  |  |  |

🔊 whoosh nhẹ ← e0.enter

*Ghi chú:* Khung móc kiêm ảnh đại diện, ĐANG CHUYỂN ĐỘNG từ khung đầu (sương trôi, máy quay phóng); chữ móc 80 px; nhãn loạt.

### S01-02 — Nó sống ở sa mạc Na míp, có chỗ cả năm mưa chưa tới một lóng tay.

**S01-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Bằng chứng khô hạn: mưa chưa tới một lóng tay

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SA-MAC | 0,0,100,100 |  |  |  |
| e2 | chữ "mưa chưa tới / một lóng tay" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S01-03 — Vậy nước từ đâu ra? Và vì sao phải chổng ngược người?

**S01-03-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Câu hỏi: nước từ đâu, sao chổng ngược; Khỉ thắc mắc

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HOI-BO | 0,0,100,100 |  |  |  |
| e2 | chữ "nước từ đâu?" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| e7 | A-KHI-THAM-HOI | 8,62,22,12.38 | pop @0.2 0.4s |  |  |

🔊 pop ← e7.enter

### S01-04 — Và con người đang dùng đúng mẹo ấy để mang nước về cho cả làng.

**S01-04-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Lời hứa: con người dùng đúng mẹo ấy mang nước về làng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-LUOI-NUI | 0,0,100,100 |  |  |  |
| e2 | chữ "cả làng có nước?" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |

## S02 · Nước đến bằng đường không khí

### S02-01 — Nước đến từ biển. Biển ở đây rất lạnh, hơi ẩm hoá thành sương mù, rồi gió đẩy sương vào sa mạc.

**S02-01-a** · span [0, 1] · vào: `crossfade` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Nước từ biển: biển lạnh sinh sương, gió đẩy vào sa mạc

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BIEN-SUONG | 0,0,100,100 |  |  |  |
| e2 | chữ "biển lạnh / sinh sương" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S02-02 — Nhưng sâu trong sa mạc, sương chỉ tới khoảng một lần mỗi tháng. Lỡ một đêm là khát cả tháng.

**S02-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Sâu trong sa mạc sương chỉ một lần mỗi tháng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-LICH | 0,0,100,100 |  |  |  |
| e2 | chữ "một lần / mỗi tháng" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

🔊 pop ← e2.enter

## S03 · Con bọ biết trước sương

### S03-01 — Lạ là con bọ biết trước sương tới. Vài giờ trước nửa đêm, chúng đã chui khỏi cát.

**S03-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Câu móc giữa video: bọ biết trước sương, chui lên trước nửa đêm

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-DEM-CHUI | 0,0,100,100 |  |  |  |
| e2 | chữ "biết trước / sương!" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

🔊 pop ← e2.enter

### S03-02 — Dấu hiệu là gió: ngay trước khi sương tới, gió đổi hướng.

**S03-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Dấu hiệu là gió đổi hướng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-GIO | 0,0,100,100 |  |  |  |
| e2 | chữ "gió đổi hướng" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |

### S03-03 — Cả đàn lóng ngóng vì lạnh, bò lên đỉnh cồn, nơi sương đọng nhiều nhất.

**S03-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Cả đàn lóng ngóng bò lên đỉnh cồn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-LEN-DINH | 0,0,100,100 |  |  |  |
| e2 | chữ "lên đỉnh cồn" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |

## S04 · Tấm lưng thành lưới hứng sương

### S04-01 — Lên tới nơi, nó quay mặt vào gió, chổng mông lên.

**S04-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Quay mặt vào gió, chổng mông, nghiêng 23 độ

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-GOC-23 | 0,0,100,100 |  |  |  |
| e2 | chữ "nghiêng 23 độ" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |

### S04-02 — Hạt sương li ti đọng trên lưng, nhập lại thành giọt to dần.

**S04-02-a** · span [0, 1] · vào: `zoom_through` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Sương li ti đọng trên lưng, nhập thành giọt

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-KL-SUONG | 0,0,100,100 |  |  |  |
| e2 | chữ "sương thành giọt" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |

### S04-03 — Giọt nặng rồi, theo rãnh trên lưng lăn thẳng xuống miệng.

**S04-03-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Giọt nặng theo rãnh lăn xuống miệng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-KL-MIENG | 0,0,100,100 |  |  |  |
| e2 | chữ "lăn vào miệng" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |

🔊 pop ← e2.enter

## S05 · Uống 30% cân nặng

### S05-01 — Có con chỉ một đêm đã uống lượng nước bằng ba mươi phần trăm cân nặng.

**S05-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Một đêm uống 30% cân nặng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-GIOT-TO | 0,0,100,100 |  |  |  |
| e2 | chữ "30% cân nặng" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |

### S05-02 — Đổi ra người, như thể bạn uống hai mươi lít nước một lúc.

**S05-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Như người uống 20 lít một lúc; Khỉ ngạc nhiên

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-20-LIT | 0,0,100,100 |  |  |  |
| e2 | chữ "như uống / 20 lít!" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| e7 | A-KHI-NGAC-NHIEN | 62,20,22,12.38 | pop @0.2 0.4s |  |  |

🔊 pop ← e7.enter

## S06 · Thí nghiệm gỡ hiểu lầm

### S06-01 — Trên mạng hay nói bí quyết là tấm lưng có u. Các nhà khoa học Thuỵ Điển đã thử bốn loài bọ trong buồng tạo sương.

**S06-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Hiểu lầm lưng có u; thí nghiệm buồng sương bốn loài

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BUONG | 0,0,100,100 |  |  |  |
| e2 | chữ "buồng tạo sương" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |

### S06-02 — Chỉ loài này chổng ngược người, và chỉ khi có sương. Bí quyết là dáng đứng, không phải cái lưng.

**S06-02-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Chỉ loài này chổng người khi có sương: bí quyết là dáng đứng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BUONG-KQ | 0,0,100,100 |  |  |  |
| e2 | chữ "bí quyết là / dáng đứng" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

## S07 · Bằng chứng sống còn

### S07-01 — Những năm hạn, các loài bọ khác gần như biến mất, còn loài này vẫn đông đúc.

**S07-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Năm hạn loài khác gần biến mất, loài này vẫn đông

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HAN | 0,0,100,100 |  |  |  |
| e2 | chữ "hạn hán / vẫn sống" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

## S08 · Lưới hứng sương và kết

### S08-01 — Ở vùng núi khô của Ma rốc, người ta căng lưới đón sương theo đúng nguyên lý ấy.

**S08-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Lời hứa: lưới đón sương ở Morocco cùng nguyên lý

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-LUOI-NUI | 0,0,100,100 |  |  |  |
| e2 | chữ "lưới đón sương" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |

### S08-02 — Sáu trăm mét vuông lưới cho sáu nghìn ba trăm lít nước mỗi ngày. Trước đó, phụ nữ mất hơn ba giờ mỗi ngày đi lấy nước.

**S08-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* 600 m² lưới cho 6.300 lít mỗi ngày; Khỉ vui

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-LUOI-MAROC | 0,0,100,100 |  |  |  |
| e2 | chữ "6.300 lít / mỗi ngày" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| e7 | A-KHI-VUI | 62,20,22,12.38 | pop @0.2 0.4s |  |  |

🔊 pop ← e2.enter

### S08-03 — Con bọ và tấm lưới, cùng uống nước từ không khí.

**S08-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Khép vòng: con bọ và tấm lưới cùng uống nước từ không khí

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BO-LUOI | 0,0,100,100 |  |  |  |
| e2 | chữ "uống nước / từ không khí" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S08-04 — *(im lặng)*

**S08-04-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Khoảng ngắt 1 giây trước giới thiệu tập sau

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BO-CHONG | 0,0,100,100 |  |  |  |

### S08-05 — Tập sau: có loài cá mà con bố mới là con mang bầu.

**S08-05-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Nối tập sau: cá ngựa bố mang bầu

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-CA-NGUA | 0,0,100,100 |  |  |  |
| e2 | chữ "tập sau: / bố mang bầu?" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S08-06 — Theo dõi Khỉ Khám Phá để không lỡ tập sau nhé!

**S08-06-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0078E0
*Mục đích:* Theo dõi để không lỡ tập sau

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e4 | A-KHI-LOGO | 17,13,50,28.1 | scale_in @0 0.4s |  |  |
| e3 | chữ "Cảm ơn bạn / đã xem!" (title, 96px, #FFC907) | 7,44,76,14.5 | fade @0 0.3s |  |  |
| ⭐ e1 | A-NUT-THEO-DOI | 19,62,46,9 | pop @0.25 0.4s | pulse |  |

🔊 click ← e1.enter
