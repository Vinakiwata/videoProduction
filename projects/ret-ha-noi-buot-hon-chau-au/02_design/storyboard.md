# Storyboard — Rét Hà Nội 12°C buốt hơn châu Âu 5°C

> Sinh tự động từ `storyboard.yaml` bằng `python -m vp design view`. Ảnh phác thảo: `storyboard.png`, `frames/`.

- **Bảng màu:** #0078E0, #FFC907, #FFFFFF, #5E270E, #FD8305, #669F2D, #0B3D91
- **Font:** Be Vietnam Pro / Be Vietnam Pro
- **Phong cách:** Minh hoạ phẳng (flat), nét tròn, bóng đổ nhẹ. Cảnh minh hoạ vẽ như phong cảnh thật bằng màu tự nhiên trong scene_colors; icon, chữ, nút dùng bảng màu Khỉ Khám Phá (xanh dương, vàng, trắng, nâu gỗ, cam, xanh lá). Khung giải thích nền xanh đậm #0B3D91 (chủ dự án chọn 28/11/2026, giữ cảm giác của kênh trước); mọi chữ đặt trên tấm nền xanh đậm. Linh vật Khỉ (PNG gốc của bộ nhận diện) phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết. Khung ngang 16:9 cho YouTube; khung điều tra thám tử xuyên suốt; chữ ở góc trên trái, Khỉ góc dưới phải.

## Thư viện asset

| Mã | Loại | Mô tả | Màu |
|---|---|---|---|
| A-HN-MUA | scene | Cầu sắt dài nhiều nhịp vắt qua sông dưới trời xám mưa phùn, vài người đi xe máy mặc áo mưa co ro, vệt mưa phùn chéo | #6F879E, #8C8C94, #5E5E66, #B4B4BC, #145A9E, #8A5A2B, #FF7A2F, #FFFFFF |
| A-CHAU-AU | scene | Phố châu Âu nắng vàng: nhà mái dốc nhiều màu, quán cà phê vỉa hè có ô, bầu trời xanh trong, nhiệt kế đường phố | #4A98D6, #3FA7E0, #F2D49B, #E3BC78, #8A5A2B, #FF7A2F, #B4B4BC, #FFFFFF |
| A-BANG | scene | Bảng điều tra bằng gỗ treo trên tường: các ảnh nghi phạm ghim bằng đinh, dây đỏ nối, giấy ghi chú | #6B4A2E, #8A5A2B, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF, #0A2A66 |
| A-HOP-HOI | scene | Sơ đồ trên nền xanh đậm: hai hộp không khí trong suốt 1 m³; hộp ấm nhiều viên bi hơi nước, hộp lạnh chỉ vài viên; nhiệt kế cạnh mỗi hộp | #0A2A66, #145A9E, #3FA7E0, #FFFFFF, #FF7A2F, #8AA6CF |
| A-THANH | scene | Sơ đồ trên nền xanh đậm: hai thanh ngang 'dẫn nhiệt' của không khí khô và không khí ẩm dài gần bằng nhau | #0A2A66, #145A9E, #3FA7E0, #FFFFFF, #FF7A2F |
| A-SOI-LEN | scene | Cận sợi len phóng to dưới kính hiển vi: các sợi vàng nâu đan chéo, giữa là nhiều túi khí tròn trong suốt | #0A2A66, #E3BC78, #F2D49B, #8A5A2B, #8AA6CF, #FFFFFF |
| A-SOI-AM | scene | Cùng sợi len phóng to nhưng giọt nước xanh chiếm chỗ các túi khí, sợi vải xẹp, mũi tên nhiệt cam thoát ra | #0A2A66, #E3BC78, #8A5A2B, #3FA7E0, #1F7FC4, #FF7A2F, #FFFFFF |
| A-CHIM-SE | scene | Chim sẻ nâu xù lông tròn như quả bóng đậu trên cành cây trơ lá, trời đông xanh nhạt | #8AA6CF, #6B4A2E, #8A5A2B, #E3BC78, #F2D49B, #5E5E66, #FFFFFF |
| A-AO-PHOI | scene | Dây phơi trong ngõ ẩm trời xám, áo len treo nhỏ giọt mãi không khô, hơi ẩm mờ | #6F879E, #8C8C94, #B4B4BC, #FF7A2F, #3FA7E0, #5E5E66, #FFFFFF |
| A-QUAT | scene | Bàn trong phòng: chiếc quạt đứng thổi gió về hai bàn tay, tay trái trần, tay phải đeo găng len ẩm có vạch lạnh xanh | #B4B4BC, #8C8C94, #E3BC78, #F2D49B, #FF7A2F, #3FA7E0, #8A5A2B, #FFFFFF |
| A-BAN-DO | scene | Bản đồ châu Á phẳng: lục địa xanh lá nâu, biển xanh; vùng áp cao Xi-bia phía trên, mũi tên gió lạnh xanh đi xuống qua biển vào miền Bắc Việt Nam | #3FA7E0, #1F7FC4, #7CC36A, #5AA84C, #E3BC78, #8A5A2B, #FFFFFF, #0A2A66 |
| A-LOP-KHI | scene | Sơ đồ cận da tay trên nền xanh đậm: lớp không khí ấm cam mỏng quanh da, mũi tên gió xanh thổi lớp ấm bay đi | #0A2A66, #145A9E, #F2D49B, #E3BC78, #FF7A2F, #3FA7E0, #FFFFFF |
| A-XE-MAY | scene | Cận người đi xe máy trên cầu sắt dưới mưa phùn, khăn bay ngược, vệt gió, đồng hồ tốc độ | #6F879E, #8C8C94, #5E5E66, #145A9E, #FF7A2F, #8A5A2B, #3FA7E0, #FFFFFF |
| A-NHA-AU | scene | Nội thất nhà châu Âu: tường dày, cửa sổ kính hai lớp có tuyết ngoài, lò sưởi dưới cửa sổ, sàn gỗ ấm, nhiệt kế trên tường | #E3BC78, #F2D49B, #8A5A2B, #6B4A2E, #FF7A2F, #B4B4BC, #8AA6CF, #FFFFFF |
| A-NHA-HN | scene | Nội thất nhà ống Hà Nội: cửa xếp sắt rộng hở, sàn gạch men ô vuông lạnh, tường quét vôi, ngoài cửa mưa phùn, nhiệt kế trên tường | #B4B4BC, #8C8C94, #6F879E, #8AA6CF, #5E5E66, #FF7A2F, #3FA7E0, #FFFFFF |
| A-24H | scene | Sơ đồ trên nền xanh đậm: hai đồng hồ — bên trái vòng tròn xanh lạnh phủ kín 24 giờ, bên phải chỉ một lát 30 phút | #0A2A66, #145A9E, #3FA7E0, #FF7A2F, #FFFFFF |
| A-HE | scene | Phố mùa hè nắng gắt: mặt trời lớn, sóng nóng bốc lên mặt đường, cây xanh, nhiệt kế 38 độ | #3FA7E0, #4A98D6, #7CC36A, #3E9B4F, #E3BC78, #FF7A2F, #B4B4BC, #FFFFFF |
| A-AO-XU-LANH | scene | Người xứ lạnh mặc áo khoác gió dày, mũ len, găng tay, giày kín, đi trên phố nắng lạnh | #4A98D6, #145A9E, #1F7FC4, #E3BC78, #F2D49B, #FF7A2F, #5E5E66, #FFFFFF |
| A-AO-LEN-GIO | scene | Người mặc nhiều lớp áo len mỏng, mũi tên gió xanh và vệt mưa phùn xuyên qua các lớp áo | #6F879E, #8C8C94, #FF7A2F, #E3BC78, #3FA7E0, #FFFFFF |
| A-NAO | scene | Màn chia đôi: trái trời xám mưa phùn, phải nắng vàng; giữa là bộ não hồng nhạt đơn giản với nhiệt kế | #6F879E, #8C8C94, #3FA7E0, #F2D49B, #E3BC78, #FF7A2F, #FFFFFF |
| A-3-LOP | scene | Sơ đồ trên nền xanh đậm: ba lớp áo xếp chồng — lớp trong mỏng xanh, lớp giữa len vàng, lớp ngoài áo gió cam có giọt mưa trượt đi | #0A2A66, #3FA7E0, #E3BC78, #FF7A2F, #FFFFFF, #145A9E |
| A-XE-CHE | scene | Người đi xe máy che kín: áo gió, khẩu trang, găng, khăn quàng cổ, mũ bảo hiểm, đường mưa phùn | #6F879E, #8C8C94, #145A9E, #FF7A2F, #E3BC78, #3FA7E0, #FFFFFF |
| A-PHONG-AM | scene | Phòng nhỏ ấm: thảm dày trên sàn gạch, khe cửa được chặn bằng gối dài, ánh đèn vàng ấm | #E3BC78, #F2D49B, #8A5A2B, #6B4A2E, #FF7A2F, #B4B4BC, #FFFFFF |
| A-NOM | scene | Cửa sổ kính mờ hơi nước có giọt chảy, tường nhà đọng nước như đổ mồ hôi, sàn gạch ướt bóng | #8AA6CF, #B4B4BC, #8C8C94, #3FA7E0, #1F7FC4, #E3BC78, #FFFFFF |
| A-KHI-THAM-HOI | mascot | Linh vật Khỉ — tham-hoi | #FFC907, #5E270E, #FD8305 |
| A-KHI-NGAC-NHIEN | mascot | Linh vật Khỉ — ngac-nhien | #FFC907, #5E270E, #FD8305 |
| A-KHI-NGAU | mascot | Linh vật Khỉ — ngau | #FFC907, #5E270E, #FD8305 |
| A-KHI-VUI | mascot | Linh vật Khỉ — vui-mung | #FFC907, #5E270E, #FD8305 |
| A-KHI-LOGO | mascot | Linh vật Khỉ — logo | #FFC907, #5E270E, #FD8305 |
| A-NUT-DANG-KY | ui | Nút bo tròn vàng chữ ĐĂNG KÝ màu nâu tối, tự thiết kế | #5E270E, #FFC907 |

## S01 · Mở đầu: Câu hỏi kịch tính

### S01-01 — Hà Nội. Mười hai độ. Khỉ đã mặc ba lớp áo, quấn hai cái khăn, mà vẫn run như cầy sấy.

**S01-01-a** · span [0.0, 0.5] · vào: `crossfade` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Nghịch lý 12°C buốt hơn 5°C, gợi câu trả lời quen thuộc rồi hứa lật lại nó

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HN-MUA | 0,0,100,100 |  |  |  |
| e1 | chữ "12°C buốt hơn / 5°C?" (label, 130px, #FFC907) | 6,7,70,34.1 |  |  |  |

🔊 whoosh nhẹ ← e0.enter

*Ghi chú:* Hà Nội sáng sớm mưa phùn, người đi xe máy co ro trên cầu Long Biên; cắt nhanh sang Khỉ trùm chăn kín mít, chỉ lộ mắt. Chữ: 12°C

**S01-01-b** · span [0.5, 1.0] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Hà Nội sáng sớm mưa phùn, người đi xe máy co ro trên cầu Long Biên; cắt nhanh sang Khỉ trù

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HN-MUA | 0,0,100,100 |  |  |  |
| e1 | chữ "12°C buốt hơn / 5°C?" (label, 130px, #FFC907) | 6,7,70,34.1 |  |  |  |

*Ghi chú:* Hà Nội sáng sớm mưa phùn, người đi xe máy co ro trên cầu Long Biên; cắt nhanh sang Khỉ trùm chăn kín mít, chỉ lộ mắt. Chữ: 12°C

### S01-02 — Thế mà sang châu Âu, năm độ thôi, Khỉ lại thấy dễ chịu! Rất nhiều người Việt đi du học, đi làm bên đó cũng kể y như vậy. Lạnh hơn bảy độ mà lại ấm hơn? Vô lý!

**S01-02-a** · span [0.0, 0.5] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Nghịch lý 12°C buốt hơn 5°C, gợi câu trả lời quen thuộc rồi hứa lật lại nó

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-CHAU-AU | 0,0,100,100 |  |  |  |
| e1 | chữ "5°C mà dễ chịu?" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Khỉ ở một thành phố châu Âu nắng, 5°C, một áo khoác, nhâm nhi cà phê ngoài trời, cười tươi. Chữ: 5°C

**S01-02-b** · span [0.5, 1.0] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Khỉ ở một thành phố châu Âu nắng, 5°C, một áo khoác, nhâm nhi cà phê ngoài trời, cười tươi

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-CHAU-AU | 0,0,100,100 |  |  |  |
| e1 | chữ "5°C mà dễ chịu?" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Khỉ ở một thành phố châu Âu nắng, 5°C, một áo khoác, nhâm nhi cà phê ngoài trời, cười tươi. Chữ: 5°C

### S01-03 — Hầu hết mọi người sẽ trả lời ngay: tại miền Bắc rét ẩm, không khí ẩm hút nhiệt nhanh hơn!

**S01-03-a** · span [0, 1] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Nghịch lý 12°C buốt hơn 5°C, gợi câu trả lời quen thuộc rồi hứa lật lại nó

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HN-MUA | 0,0,100,100 |  |  |  |
| e1 | chữ ""Tại rét ẩm!"" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Bong bóng lời thoại nhiều người: "Tại rét ẩm!"

### S01-04 — Nghe rất hợp lý. Nhưng khi Khỉ đi tìm bằng chứng, câu trả lời đó hóa ra chỉ đúng một phần rất nhỏ. Thủ phạm thật sự đang trốn ngay trong tủ quần áo và trong căn nhà của bạn. Đi điều tra cùng Khỉ nhé!

**S01-04-a** · span [0.0, 0.333] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Nghịch lý 12°C buốt hơn 5°C, gợi câu trả lời quen thuộc rồi hứa lật lại nó

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BANG | 0,0,100,100 |  |  |  |
| e1 | chữ "chỉ đúng một phần" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Khỉ cầm kính lúp; tủ quần áo và ngôi nhà có dấu hỏi lớn; logo Khỉ Khám Phá

**S01-04-b** · span [0.333, 0.667] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Khỉ cầm kính lúp; tủ quần áo và ngôi nhà có dấu hỏi lớn; logo Khỉ Khám Phá

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BANG | 0,0,100,100 |  |  |  |
| e1 | chữ "chỉ đúng một phần" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Khỉ cầm kính lúp; tủ quần áo và ngôi nhà có dấu hỏi lớn; logo Khỉ Khám Phá

**S01-04-c** · span [0.667, 1.0] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Khỉ cầm kính lúp; tủ quần áo và ngôi nhà có dấu hỏi lớn; logo Khỉ Khám Phá

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-BANG | 0,0,100,100 |  |  |  |
| e1 | chữ "chỉ đúng một phần" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |
| ⭐ e7 | A-KHI-THAM-HOI | 75,50,20,35.6 | pop @0.05 0.4s | bob |  |

🔊 pop ← e7.enter

*Ghi chú:* Khỉ cầm kính lúp; tủ quần áo và ngôi nhà có dấu hỏi lớn; logo Khỉ Khám Phá

### S01-05 — *(im lặng)*

**S01-05-a** · span [0, 1] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Nghịch lý 12°C buốt hơn 5°C, gợi câu trả lời quen thuộc rồi hứa lật lại nó

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BANG | 0,0,100,100 |  |  |  |

*Ghi chú:* Logo Khỉ Khám Phá bật ra, nhạc hiệu ngắn; chuyển sang bảng điều tra

## S02 · Nghi phạm số một: không khí ẩm hút nhiệt

### S02-01 — Nghi phạm đầu tiên ai cũng biết: độ ẩm. Những ngày rét ở miền Bắc, độ ẩm thường trên tám mươi lăm phần trăm, có hôm mưa phùn cả ngày.

**S02-01-a** · span [0.0, 0.5] · vào: `crossfade` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Kiểm chứng: hơi nước trong không khí lạnh quá ít để làm không khí dẫn nhiệt hơn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BANG | 0,0,100,100 |  |  |  |
| e1 | chữ "độ ẩm trên 85%" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Bảng điều tra kiểu thám tử, ảnh nghi phạm: giọt hơi nước đeo kính đen; nhãn "độ ẩm > 85%"

**S02-01-b** · span [0.5, 1.0] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Bảng điều tra kiểu thám tử, ảnh nghi phạm: giọt hơi nước đeo kính đen; nhãn "độ ẩm > 85%"

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HN-MUA | 0,0,100,100 |  |  |  |
| e1 | chữ "độ ẩm trên 85%" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Bảng điều tra kiểu thám tử, ảnh nghi phạm: giọt hơi nước đeo kính đen; nhãn "độ ẩm > 85%"

### S02-02 — Còn mùa đông châu Âu, nhất là vùng sâu trong lục địa, thường khô hơn.

**S02-02-a** · span [0, 1] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Kiểm chứng: hơi nước trong không khí lạnh quá ít để làm không khí dẫn nhiệt hơn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-CHAU-AU | 0,0,100,100 |  |  |  |
| e1 | chữ "châu Âu: khô hơn" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Bản đồ châu Âu tông khô, nhãn "khô hơn"

### S02-03 — Lý thuyết phổ biến là: nước dẫn nhiệt tốt hơn không khí, vậy không khí càng nhiều hơi nước thì càng lấy nhiệt cơ thể nhanh hơn.

**S02-03-a** · span [0.0, 0.5] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Kiểm chứng: hơi nước trong không khí lạnh quá ít để làm không khí dẫn nhiệt hơn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-LOP-KHI | 0,0,100,100 |  |  |  |
| e1 | chữ "nước dẫn nhiệt tốt?" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Mũi tên nhiệt từ người sang không khí; giọt nước to có nhãn "dẫn nhiệt tốt"

**S02-03-b** · span [0.5, 1.0] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Mũi tên nhiệt từ người sang không khí; giọt nước to có nhãn "dẫn nhiệt tốt"

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-LOP-KHI | 0,0,100,100 |  |  |  |
| e1 | chữ "nước dẫn nhiệt tốt?" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Mũi tên nhiệt từ người sang không khí; giọt nước to có nhãn "dẫn nhiệt tốt"

### S02-04 — Nhưng khoan, Khỉ phải kiểm tra xem trong không khí thật sự có bao nhiêu nước.

**S02-04-a** · span [0, 1] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Kiểm chứng: hơi nước trong không khí lạnh quá ít để làm không khí dẫn nhiệt hơn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HOP-HOI | 0,0,100,100 |  |  |  |
| e1 | chữ "khoan đã!" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Khỉ giơ tay "khoan đã", cầm kính lúp soi vào không khí

### S02-05 — Không khí càng lạnh thì càng chứa được ít hơi nước.

**S02-05-a** · span [0, 1] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Kiểm chứng: hơi nước trong không khí lạnh quá ít để làm không khí dẫn nhiệt hơn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HOP-HOI | 0,0,100,100 |  |  |  |
| e1 | chữ "ít hơi nước" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Hộp trong suốt 1 m³ không khí; trời càng lạnh, hộp càng ít viên bi hơi nước

### S02-06 — Kể cả khi độ ẩm lên tới chín mươi phần trăm, lượng hơi nước thật trong không khí lạnh vẫn chỉ là một phần rất nhỏ, chưa tới vài phần trăm.

**S02-06-a** · span [0.0, 0.5] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Kiểm chứng: hơi nước trong không khí lạnh quá ít để làm không khí dẫn nhiệt hơn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HOP-HOI | 0,0,100,100 |  |  |  |
| e1 | chữ "chưa tới vài / phần trăm" (label, 84px, #FFC907) | 6,7,52,22.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Hộp 1 m³ ghi 90% vẫn gần như trống, chỉ vài viên bi hơi nước

**S02-06-b** · span [0.5, 1.0] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Hộp 1 m³ ghi 90% vẫn gần như trống, chỉ vài viên bi hơi nước

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HOP-HOI | 0,0,100,100 |  |  |  |
| e1 | chữ "chưa tới vài / phần trăm" (label, 84px, #FFC907) | 6,7,52,22.2 |  |  |  |

*Ghi chú:* Hộp 1 m³ ghi 90% vẫn gần như trống, chỉ vài viên bi hơi nước

### S02-07 — Phần nhỏ xíu đó gần như không làm thay đổi khả năng dẫn nhiệt của không khí.

**S02-07-a** · span [0, 1] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Kiểm chứng: hơi nước trong không khí lạnh quá ít để làm không khí dẫn nhiệt hơn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-THANH | 0,0,100,100 |  |  |  |
| e1 | chữ "dẫn nhiệt gần / như bằng nhau" (label, 84px, #FFC907) | 6,7,52,22.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Hai thanh so sánh dẫn nhiệt: không khí khô và không khí ẩm gần như bằng nhau

### S02-08 — Các nhà khí tượng thậm chí có một câu nói vui: ở dưới không độ, mọi cái lạnh đều là lạnh khô. Vậy là nghi phạm số một có bằng chứng ngoại phạm, ít nhất là theo kiểu chúng ta vẫn nghĩ.

**S02-08-a** · span [0.0, 0.333] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Kiểm chứng: hơi nước trong không khí lạnh quá ít để làm không khí dẫn nhiệt hơn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BANG | 0,0,100,100 |  |  |  |
| e1 | chữ "chưa đủ bằng chứng" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Đóng dấu "CHƯA ĐỦ BẰNG CHỨNG" lên ảnh giọt nước

**S02-08-b** · span [0.333, 0.667] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Đóng dấu "CHƯA ĐỦ BẰNG CHỨNG" lên ảnh giọt nước

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BANG | 0,0,100,100 |  |  |  |
| e1 | chữ "chưa đủ bằng chứng" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Đóng dấu "CHƯA ĐỦ BẰNG CHỨNG" lên ảnh giọt nước

**S02-08-c** · span [0.667, 1.0] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Đóng dấu "CHƯA ĐỦ BẰNG CHỨNG" lên ảnh giọt nước

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-BANG | 0,0,100,100 |  |  |  |
| e1 | chữ "chưa đủ bằng chứng" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |
| ⭐ e7 | A-KHI-NGAC-NHIEN | 75,50,20,35.6 | pop @0.05 0.4s | bob |  |

🔊 pop ← e7.enter

*Ghi chú:* Đóng dấu "CHƯA ĐỦ BẰNG CHỨNG" lên ảnh giọt nước

### S02-09 — Nhưng hơi nước vẫn có tội, chỉ là nó gây án theo một cách khác. Hãy nhìn vào chiếc áo bạn đang mặc.

**S02-09-a** · span [0.0, 0.5] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Kiểm chứng: hơi nước trong không khí lạnh quá ít để làm không khí dẫn nhiệt hơn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SOI-LEN | 0,0,100,100 |  |  |  |

*Ghi chú:* Ống kính chuyển sang chiếc áo len

**S02-09-b** · span [0.5, 1.0] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Ống kính chuyển sang chiếc áo len

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SOI-LEN | 0,0,100,100 |  |  |  |

*Ghi chú:* Ống kính chuyển sang chiếc áo len

### S02-10 — *(im lặng)*

**S02-10-a** · span [0, 1] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Kiểm chứng: hơi nước trong không khí lạnh quá ít để làm không khí dẫn nhiệt hơn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SOI-LEN | 0,0,100,100 |  |  |  |

*Ghi chú:* Ống kính tiến vào chiếc áo len, sợi vải hiện dần

## S03 · Thủ phạm số một: chiếc áo bị ngấm nước

### S03-01 — Áo ấm không tự sinh ra nhiệt. Bí mật của nó là giữ lại những túi không khí nhỏ xíu giữa các sợi vải.

**S03-01-a** · span [0.0, 0.5] · vào: `crossfade` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Thủ phạm 1: áo và da bị ẩm mất túi khí cách nhiệt, có thí nghiệm tự làm

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SOI-LEN | 0,0,100,100 |  |  |  |
| e1 | chữ "túi khí = / cách nhiệt" (label, 84px, #FFC907) | 6,7,52,22.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Phóng to sợi len dưới kính hiển vi: hàng triệu túi khí nhỏ

**S03-01-b** · span [0.5, 1.0] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Phóng to sợi len dưới kính hiển vi: hàng triệu túi khí nhỏ

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SOI-LEN | 0,0,100,100 |  |  |  |
| e1 | chữ "túi khí = / cách nhiệt" (label, 84px, #FFC907) | 6,7,52,22.2 |  |  |  |

*Ghi chú:* Phóng to sợi len dưới kính hiển vi: hàng triệu túi khí nhỏ

### S03-02 — Không khí đứng yên là chất cách nhiệt rất tốt, giống lớp lông xù của chim sẻ mùa đông.

**S03-02-a** · span [0, 1] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Thủ phạm 1: áo và da bị ẩm mất túi khí cách nhiệt, có thí nghiệm tự làm

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-CHIM-SE | 0,0,100,100 |  |  |  |

*Ghi chú:* Chim sẻ xù lông trên cành

### S03-03 — Khi trời mưa phùn và độ ẩm gần bão hòa, hơi nước có thể đọng lại trên sợi vải và trên da. Nước chiếm chỗ của túi khí, và nước dẫn nhiệt mạnh hơn không khí đứng yên rất nhiều.

**S03-03-a** · span [0.0, 0.5] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Thủ phạm 1: áo và da bị ẩm mất túi khí cách nhiệt, có thí nghiệm tự làm

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SOI-AM | 0,0,100,100 |  |  |  |
| e1 | chữ "nước chiếm chỗ / túi khí" (label, 84px, #FFC907) | 6,7,52,22.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Mưa phùn bám vào sợi vải, túi khí bị nước chiếm chỗ, sợi vải xẹp xuống

**S03-03-b** · span [0.5, 1.0] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Mưa phùn bám vào sợi vải, túi khí bị nước chiếm chỗ, sợi vải xẹp xuống

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SOI-AM | 0,0,100,100 |  |  |  |
| e1 | chữ "nước chiếm chỗ / túi khí" (label, 84px, #FFC907) | 6,7,52,22.2 |  |  |  |

*Ghi chú:* Mưa phùn bám vào sợi vải, túi khí bị nước chiếm chỗ, sợi vải xẹp xuống

### S03-04 — Thế là chiếc áo mất dần khả năng cách nhiệt. Các nhà vật lý cho rằng đây là một trong những lý do chính khiến rét ẩm thấy buốt hơn, dù khoa học vẫn chưa đo được hết từng yếu tố.

**S03-04-a** · span [0.0, 0.333] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Thủ phạm 1: áo và da bị ẩm mất túi khí cách nhiệt, có thí nghiệm tự làm

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SOI-AM | 0,0,100,100 |  |  |  |
| e1 | chữ "giả thuyết hàng đầu" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Nhãn "giả thuyết hàng đầu"; mũi tên nhiệt thoát qua áo ẩm

**S03-04-b** · span [0.333, 0.667] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Nhãn "giả thuyết hàng đầu"; mũi tên nhiệt thoát qua áo ẩm

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SOI-AM | 0,0,100,100 |  |  |  |
| e1 | chữ "giả thuyết hàng đầu" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Nhãn "giả thuyết hàng đầu"; mũi tên nhiệt thoát qua áo ẩm

**S03-04-c** · span [0.667, 1.0] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Nhãn "giả thuyết hàng đầu"; mũi tên nhiệt thoát qua áo ẩm

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SOI-AM | 0,0,100,100 |  |  |  |
| e1 | chữ "giả thuyết hàng đầu" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Nhãn "giả thuyết hàng đầu"; mũi tên nhiệt thoát qua áo ẩm

### S03-05 — Thêm nữa, khi da và áo đã ẩm, trong không khí bão hòa hơi nước, chúng rất lâu khô. Bạn cứ âm ỉ bị lạnh mãi, không dứt.

**S03-05-a** · span [0.0, 0.5] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Thủ phạm 1: áo và da bị ẩm mất túi khí cách nhiệt, có thí nghiệm tự làm

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-AO-PHOI | 0,0,100,100 |  |  |  |

*Ghi chú:* Áo phơi mãi không khô; Khỉ rùng mình

**S03-05-b** · span [0.5, 1.0] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Áo phơi mãi không khô; Khỉ rùng mình

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-AO-PHOI | 0,0,100,100 |  |  |  |

*Ghi chú:* Áo phơi mãi không khô; Khỉ rùng mình

### S03-06 — Thử ngay nhé: một tay khô, một tay đeo chiếc găng len hơi ẩm, cùng đưa ra trước quạt. Chỉ vài chục giây thôi, bạn sẽ thấy tay đeo găng ẩm lạnh hơn hẳn. Một chiếc găng ướt còn tệ hơn không đeo gì!

**S03-06-a** · span [0.0, 0.333] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Thủ phạm 1: áo và da bị ẩm mất túi khí cách nhiệt, có thí nghiệm tự làm

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-QUAT | 0,0,100,100 |  |  |  |
| e1 | chữ "thử: găng ẩm / trước quạt" (label, 84px, #FFC907) | 6,7,52,22.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Thí nghiệm: Khỉ đặt hai tay trước quạt, một tay khô, một tay găng len ẩm; vạch lạnh xanh quanh tay găng ẩm

**S03-06-b** · span [0.333, 0.667] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Thí nghiệm: Khỉ đặt hai tay trước quạt, một tay khô, một tay găng len ẩm; vạch lạnh xanh q

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-QUAT | 0,0,100,100 |  |  |  |
| e1 | chữ "thử: găng ẩm / trước quạt" (label, 84px, #FFC907) | 6,7,52,22.2 |  |  |  |

*Ghi chú:* Thí nghiệm: Khỉ đặt hai tay trước quạt, một tay khô, một tay găng len ẩm; vạch lạnh xanh quanh tay găng ẩm

**S03-06-c** · span [0.667, 1.0] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Thí nghiệm: Khỉ đặt hai tay trước quạt, một tay khô, một tay găng len ẩm; vạch lạnh xanh q

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-QUAT | 0,0,100,100 |  |  |  |
| e1 | chữ "thử: găng ẩm / trước quạt" (label, 84px, #FFC907) | 6,7,52,22.2 |  |  |  |

*Ghi chú:* Thí nghiệm: Khỉ đặt hai tay trước quạt, một tay khô, một tay găng len ẩm; vạch lạnh xanh quanh tay găng ẩm

### S03-07 — *(im lặng)*

**S03-07-a** · span [0, 1] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Thủ phạm 1: áo và da bị ẩm mất túi khí cách nhiệt, có thí nghiệm tự làm

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-QUAT | 0,0,100,100 |  |  |  |

*Ghi chú:* Vạch lạnh xanh lan quanh găng ẩm; Khỉ rụt tay

## S04 · Thủ phạm số hai: gió mùa Đông Bắc

### S04-01 — Cái lạnh miền Bắc đến từ rất xa, từ vùng áp cao Xi bia.

**S04-01-a** · span [0, 1] · vào: `crossfade` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Thủ phạm 2: gió mùa Đông Bắc và gió khi đi xe máy thổi bay lớp khí ấm quanh da

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BAN-DO | 0,0,100,100 |  |  |  |
| e1 | chữ "áp cao Xi-bia" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Bản đồ: khối khí lạnh từ Xi-bia di chuyển xuống phía Nam

### S04-02 — Gió mùa Đông Bắc thổi xuống, và trên đường đi qua biển, nó nhặt thêm hơi ẩm. Đó là lý do chúng ta có những đợt rét ẩm mưa phùn rất đặc trưng.

**S04-02-a** · span [0.0, 0.5] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Thủ phạm 2: gió mùa Đông Bắc và gió khi đi xe máy thổi bay lớp khí ấm quanh da

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BAN-DO | 0,0,100,100 |  |  |  |

*Ghi chú:* Mũi tên gió đi qua biển, nhặt hơi ẩm, tràn vào Bắc Bộ

**S04-02-b** · span [0.5, 1.0] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Mũi tên gió đi qua biển, nhặt hơi ẩm, tràn vào Bắc Bộ

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BAN-DO | 0,0,100,100 |  |  |  |

*Ghi chú:* Mũi tên gió đi qua biển, nhặt hơi ẩm, tràn vào Bắc Bộ

### S04-03 — Nhưng điều quan trọng hơn là gió. Gió thổi đi lớp không khí ấm mỏng mà cơ thể vừa làm nóng quanh da, thay vào đó là không khí lạnh mới. Đây là hiệu ứng mà dự báo thời tiết gọi là nhiệt độ cảm nhận.

**S04-03-a** · span [0.0, 0.333] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Thủ phạm 2: gió mùa Đông Bắc và gió khi đi xe máy thổi bay lớp khí ấm quanh da

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-LOP-KHI | 0,0,100,100 |  |  |  |
| e1 | chữ "nhiệt độ cảm nhận" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Lớp không khí ấm quanh da bị gió thổi bay; nhãn "nhiệt độ cảm nhận"

**S04-03-b** · span [0.333, 0.667] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Lớp không khí ấm quanh da bị gió thổi bay; nhãn "nhiệt độ cảm nhận"

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-LOP-KHI | 0,0,100,100 |  |  |  |
| e1 | chữ "nhiệt độ cảm nhận" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Lớp không khí ấm quanh da bị gió thổi bay; nhãn "nhiệt độ cảm nhận"

**S04-03-c** · span [0.667, 1.0] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Lớp không khí ấm quanh da bị gió thổi bay; nhãn "nhiệt độ cảm nhận"

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-LOP-KHI | 0,0,100,100 |  |  |  |
| e1 | chữ "nhiệt độ cảm nhận" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Lớp không khí ấm quanh da bị gió thổi bay; nhãn "nhiệt độ cảm nhận"

### S04-04 — Và người Hà Nội có một bí kíp làm mọi thứ tệ hơn: đi xe máy! Chạy bốn mươi cây số một giờ giữa trời mười hai độ, cơ thể bạn đang hứng một luồng gió mạnh, cộng thêm mưa phùn làm ướt áo.

**S04-04-a** · span [0.0, 0.333] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Thủ phạm 2: gió mùa Đông Bắc và gió khi đi xe máy thổi bay lớp khí ấm quanh da

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-XE-MAY | 0,0,100,100 |  |  |  |
| e1 | chữ "40 km/h giữa / trời 12°C" (label, 84px, #FFC907) | 6,7,52,22.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Khỉ đi xe máy trên cầu Long Biên, gió thổi tung khăn, mưa phùn quất vào áo; đồng hồ tốc độ 40 km/h

**S04-04-b** · span [0.333, 0.667] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Khỉ đi xe máy trên cầu Long Biên, gió thổi tung khăn, mưa phùn quất vào áo; đồng hồ tốc độ

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-XE-MAY | 0,0,100,100 |  |  |  |
| e1 | chữ "40 km/h giữa / trời 12°C" (label, 84px, #FFC907) | 6,7,52,22.2 |  |  |  |

*Ghi chú:* Khỉ đi xe máy trên cầu Long Biên, gió thổi tung khăn, mưa phùn quất vào áo; đồng hồ tốc độ 40 km/h

**S04-04-c** · span [0.667, 1.0] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Khỉ đi xe máy trên cầu Long Biên, gió thổi tung khăn, mưa phùn quất vào áo; đồng hồ tốc độ

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-XE-MAY | 0,0,100,100 |  |  |  |
| e1 | chữ "40 km/h giữa / trời 12°C" (label, 84px, #FFC907) | 6,7,52,22.2 |  |  |  |

*Ghi chú:* Khỉ đi xe máy trên cầu Long Biên, gió thổi tung khăn, mưa phùn quất vào áo; đồng hồ tốc độ 40 km/h

### S04-05 — Ba thủ phạm cùng lúc: lạnh, gió, ẩm!

**S04-05-a** · span [0, 1] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Thủ phạm 2: gió mùa Đông Bắc và gió khi đi xe máy thổi bay lớp khí ấm quanh da

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-XE-MAY | 0,0,100,100 |  |  |  |

*Ghi chú:* Ba nhãn bật lần lượt quanh Khỉ: lạnh, gió, ẩm

### S04-06 — *(im lặng)*

**S04-06-a** · span [0, 1] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Thủ phạm 2: gió mùa Đông Bắc và gió khi đi xe máy thổi bay lớp khí ấm quanh da

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NHA-AU | 0,0,100,100 |  |  |  |

*Ghi chú:* Mũi tên gió quét ngang khung, chuyển sang hai ngôi nhà

## S05 · Thủ phạm số ba: ngôi nhà không có lò sưởi

### S05-01 — Đây mới là điểm khác biệt lớn nhất mà ít ai để ý. Ở châu Âu, người ta chỉ chịu lạnh trong lúc ở ngoài đường.

**S05-01-a** · span [0.0, 0.5] · vào: `crossfade` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Thủ phạm 3: nhà không sưởi nên lạnh 24 giờ, khác châu Âu chỉ lạnh lúc ra đường

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-CHAU-AU | 0,0,100,100 |  |  |  |
| e1 | chữ "trong nhà 20°C" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Chia đôi màn hình: nhà châu Âu tường dày, cửa kính hai lớp, nhiệt kế trong nhà 20°C

**S05-01-b** · span [0.5, 1.0] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Chia đôi màn hình: nhà châu Âu tường dày, cửa kính hai lớp, nhiệt kế trong nhà 20°C

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NHA-AU | 0,0,100,100 |  |  |  |
| e1 | chữ "trong nhà 20°C" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Chia đôi màn hình: nhà châu Âu tường dày, cửa kính hai lớp, nhiệt kế trong nhà 20°C

### S05-02 — Vừa bước vào nhà, văn phòng, xe buýt, tàu điện, là có hệ thống sưởi, ấm áp như mùa xuân. Nhà cửa ở đó được xây để giữ nhiệt: tường dày, cửa kính nhiều lớp, khe hở được bịt kín.

**S05-02-a** · span [0.0, 0.5] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Thủ phạm 3: nhà không sưởi nên lạnh 24 giờ, khác châu Âu chỉ lạnh lúc ra đường

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NHA-AU | 0,0,100,100 |  |  |  |

*Ghi chú:* Người bước vào nhà cởi áo khoác; biểu tượng lò sưởi

**S05-02-b** · span [0.5, 1.0] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Người bước vào nhà cởi áo khoác; biểu tượng lò sưởi

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NHA-AU | 0,0,100,100 |  |  |  |

*Ghi chú:* Người bước vào nhà cởi áo khoác; biểu tượng lò sưởi

### S05-03 — Còn ở miền Bắc, phần lớn nhà cửa được thiết kế để chống nóng cho mùa hè dài. Thông thoáng, cửa rộng, sàn gạch men mát lạnh.

**S05-03-a** · span [0.0, 0.5] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Thủ phạm 3: nhà không sưởi nên lạnh 24 giờ, khác châu Âu chỉ lạnh lúc ra đường

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NHA-HN | 0,0,100,100 |  |  |  |
| e1 | chữ "trong nhà 14°C" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Nhà ống Hà Nội cửa rộng, sàn gạch men; nhiệt kế trong nhà 14°C

**S05-03-b** · span [0.5, 1.0] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Nhà ống Hà Nội cửa rộng, sàn gạch men; nhiệt kế trong nhà 14°C

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NHA-HN | 0,0,100,100 |  |  |  |
| e1 | chữ "trong nhà 14°C" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Nhà ống Hà Nội cửa rộng, sàn gạch men; nhiệt kế trong nhà 14°C

### S05-04 — Khi mùa đông đến, rất nhiều nhà không có sưởi, nên nhiệt độ trong nhà cũng chỉ cao hơn ngoài trời một chút.

**S05-04-a** · span [0.0, 0.5] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Thủ phạm 3: nhà không sưởi nên lạnh 24 giờ, khác châu Âu chỉ lạnh lúc ra đường

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NHA-HN | 0,0,100,100 |  |  |  |

*Ghi chú:* Hai nhiệt kế trong và ngoài gần bằng nhau

**S05-04-b** · span [0.5, 1.0] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Hai nhiệt kế trong và ngoài gần bằng nhau

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NHA-HN | 0,0,100,100 |  |  |  |

*Ghi chú:* Hai nhiệt kế trong và ngoài gần bằng nhau

### S05-05 — Nghĩa là ở châu Âu, bạn lạnh vài chục phút mỗi ngày. Ở Hà Nội, bạn lạnh gần như cả ngày lẫn đêm: lúc ăn, lúc học, lúc ngủ, lúc tắm. Cơ thể không bao giờ được nạp lại hơi ấm.

**S05-05-a** · span [0.0, 0.333] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Thủ phạm 3: nhà không sưởi nên lạnh 24 giờ, khác châu Âu chỉ lạnh lúc ra đường

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NHA-AU | 0,0,100,100 |  |  |  |

*Ghi chú:* Khỉ đặt chân trần xuống sàn gạch, giật mình; Khỉ ăn, học, ngủ đều trùm áo khoác

**S05-05-b** · span [0.333, 0.667] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Khỉ đặt chân trần xuống sàn gạch, giật mình; Khỉ ăn, học, ngủ đều trùm áo khoác

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NHA-AU | 0,0,100,100 |  |  |  |

*Ghi chú:* Khỉ đặt chân trần xuống sàn gạch, giật mình; Khỉ ăn, học, ngủ đều trùm áo khoác

**S05-05-c** · span [0.667, 1.0] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Khỉ đặt chân trần xuống sàn gạch, giật mình; Khỉ ăn, học, ngủ đều trùm áo khoác

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NHA-HN | 0,0,100,100 |  |  |  |

*Ghi chú:* Khỉ đặt chân trần xuống sàn gạch, giật mình; Khỉ ăn, học, ngủ đều trùm áo khoác

### S05-06 — Không phải mười hai độ lạnh hơn năm độ, mà là mười hai độ suốt hai mươi tư giờ, so với năm độ trong ba mươi phút.

**S05-06-a** · span [0.0, 0.5] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Thủ phạm 3: nhà không sưởi nên lạnh 24 giờ, khác châu Âu chỉ lạnh lúc ra đường

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-24H | 0,0,100,100 |  |  |  |
| e1 | chữ "12°C × 24 giờ vs / 5°C × 30 phút" (label, 84px, #FFC907) | 6,7,52,22.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Chữ to: 12°C × 24 giờ vs 5°C × 30 phút

**S05-06-b** · span [0.5, 1.0] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Chữ to: 12°C × 24 giờ vs 5°C × 30 phút

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-24H | 0,0,100,100 |  |  |  |
| e1 | chữ "12°C × 24 giờ vs / 5°C × 30 phút" (label, 84px, #FFC907) | 6,7,52,22.2 |  |  |  |

*Ghi chú:* Chữ to: 12°C × 24 giờ vs 5°C × 30 phút

### S05-07 — *(im lặng)*

**S05-07-a** · span [0, 1] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Thủ phạm 3: nhà không sưởi nên lạnh 24 giờ, khác châu Âu chỉ lạnh lúc ra đường

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-24H | 0,0,100,100 |  |  |  |

*Ghi chú:* Hai nhiệt kế đặt cạnh nhau, đồng hồ 24 giờ quay

## S06 · Thủ phạm số bốn: cơ thể quen nóng và cách ta mặc

### S06-01 — Thủ phạm cuối cùng là chính cơ thể chúng ta. Người miền Bắc vừa trải qua một mùa hè dài, nóng bức. Cơ thể đã quen với nóng, nên khi rét về, cú sốc chênh lệch càng thấy rõ.

**S06-01-a** · span [0.0, 0.5] · vào: `crossfade` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Thủ phạm 4: cơ thể quen nóng, mặc thiếu lớp chắn gió, và kỳ vọng của não

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HE | 0,0,100,100 |  |  |  |
| e1 | chữ "quen nóng 38°C" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Khỉ đổ mồ hôi giữa trưa hè 38°C, tua nhanh sang mùa đông run rẩy

**S06-01-b** · span [0.5, 1.0] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Khỉ đổ mồ hôi giữa trưa hè 38°C, tua nhanh sang mùa đông run rẩy

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HN-MUA | 0,0,100,100 |  |  |  |
| e1 | chữ "quen nóng 38°C" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Khỉ đổ mồ hôi giữa trưa hè 38°C, tua nhanh sang mùa đông run rẩy

### S06-02 — Và còn chuyện ăn mặc. Ở xứ lạnh, ai cũng có đồ chuyên dụng: áo khoác chống gió, chống nước, giày kín, mũ, găng tay.

**S06-02-a** · span [0.0, 0.5] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Thủ phạm 4: cơ thể quen nóng, mặc thiếu lớp chắn gió, và kỳ vọng của não

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-AO-XU-LANH | 0,0,100,100 |  |  |  |

*Ghi chú:* Người châu Âu mặc áo khoác gió, mũ, găng

**S06-02-b** · span [0.5, 1.0] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Người châu Âu mặc áo khoác gió, mũ, găng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-AO-XU-LANH | 0,0,100,100 |  |  |  |

*Ghi chú:* Người châu Âu mặc áo khoác gió, mũ, găng

### S06-03 — Ở mình, rét chỉ kéo dài vài tháng, nên nhiều người mặc nhiều lớp áo len nhưng không có lớp ngoài chống gió, chống ẩm. Gió và mưa phùn cứ thế xuyên qua.

**S06-03-a** · span [0.0, 0.5] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Thủ phạm 4: cơ thể quen nóng, mặc thiếu lớp chắn gió, và kỳ vọng của não

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-AO-LEN-GIO | 0,0,100,100 |  |  |  |
| e1 | chữ "thiếu lớp chắn gió" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Mũi tên gió xuyên qua nhiều lớp áo len

**S06-03-b** · span [0.5, 1.0] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Mũi tên gió xuyên qua nhiều lớp áo len

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-AO-LEN-GIO | 0,0,100,100 |  |  |  |
| e1 | chữ "thiếu lớp chắn gió" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Mũi tên gió xuyên qua nhiều lớp áo len

### S06-04 — Cuối cùng, não bộ cũng góp phần. Khi nhìn thấy trời xám xịt, mưa phùn, ta chờ đợi sẽ lạnh, và cảm thấy lạnh hơn. Còn nắng vàng châu Âu làm ta thấy ấm áp, dù nhiệt kế nói ngược lại.

**S06-04-a** · span [0.0, 0.333] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Thủ phạm 4: cơ thể quen nóng, mặc thiếu lớp chắn gió, và kỳ vọng của não

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NAO | 0,0,100,100 |  |  |  |
| e1 | chữ "não chờ đợi lạnh" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Trời xám bên trái, nắng vàng bên phải; bộ não có biểu tượng nhiệt kế

**S06-04-b** · span [0.333, 0.667] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Trời xám bên trái, nắng vàng bên phải; bộ não có biểu tượng nhiệt kế

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NAO | 0,0,100,100 |  |  |  |
| e1 | chữ "não chờ đợi lạnh" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Trời xám bên trái, nắng vàng bên phải; bộ não có biểu tượng nhiệt kế

**S06-04-c** · span [0.667, 1.0] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Trời xám bên trái, nắng vàng bên phải; bộ não có biểu tượng nhiệt kế

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NAO | 0,0,100,100 |  |  |  |
| e1 | chữ "não chờ đợi lạnh" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Trời xám bên trái, nắng vàng bên phải; bộ não có biểu tượng nhiệt kế

### S06-05 — *(im lặng)*

**S06-05-a** · span [0, 1] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Thủ phạm 4: cơ thể quen nóng, mặc thiếu lớp chắn gió, và kỳ vọng của não

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BANG | 0,0,100,100 |  |  |  |

*Ghi chú:* Bốn ảnh thủ phạm bay lên bảng điều tra

## S07 · Phá án và mẹo chống rét kiểu khoa học

### S07-01 — Vậy là vụ án đã được phá! Rét Hà Nội buốt không phải chỉ vì không khí ẩm hút nhiệt. Mà là do bốn thủ phạm cùng ra tay.

**S07-01-a** · span [0.0, 0.5] · vào: `crossfade` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Tóm 4 thủ phạm và biến thành mẹo mặc 3 lớp, giữ khô, che gió, giữ ấm phòng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BANG | 0,0,100,100 |  |  |  |
| e1 | chữ "4 thủ phạm" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Bảng điều tra hoàn chỉnh: 4 thủ phạm nối dây đỏ vào ảnh "RÉT BUỐT HÀ NỘI"

**S07-01-b** · span [0.5, 1.0] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Bảng điều tra hoàn chỉnh: 4 thủ phạm nối dây đỏ vào ảnh "RÉT BUỐT HÀ NỘI"

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BANG | 0,0,100,100 |  |  |  |
| e1 | chữ "4 thủ phạm" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Bảng điều tra hoàn chỉnh: 4 thủ phạm nối dây đỏ vào ảnh "RÉT BUỐT HÀ NỘI"

### S07-02 — Áo bị ẩm mất khả năng cách nhiệt. Gió mùa và gió khi đi xe máy. Nhà không có sưởi nên lạnh cả ngày. Và cơ thể quen nóng, cộng với cách mặc chưa đúng.

**S07-02-a** · span [0.0, 0.5] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Tóm 4 thủ phạm và biến thành mẹo mặc 3 lớp, giữ khô, che gió, giữ ấm phòng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BANG | 0,0,100,100 |  |  |  |

*Ghi chú:* Từng ảnh thủ phạm sáng lên lần lượt

**S07-02-b** · span [0.5, 1.0] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Từng ảnh thủ phạm sáng lên lần lượt

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BANG | 0,0,100,100 |  |  |  |

*Ghi chú:* Từng ảnh thủ phạm sáng lên lần lượt

### S07-03 — Biết thủ phạm rồi thì chống rét cũng dễ hơn. Mặc ba lớp: lớp trong giữ khô, lớp giữa giữ ấm như len hay lông vũ, và lớp ngoài chống gió, chống nước. Lớp ngoài này quan trọng nhất vào ngày mưa phùn.

**S07-03-a** · span [0.0, 0.333] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Tóm 4 thủ phạm và biến thành mẹo mặc 3 lớp, giữ khô, che gió, giữ ấm phòng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-3-LOP | 0,0,100,100 |  |  |  |
| e1 | chữ "khô, ấm, chắn gió" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Khỉ mặc lần lượt 3 lớp; nhãn "khô – ấm – chắn gió"

**S07-03-b** · span [0.333, 0.667] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Khỉ mặc lần lượt 3 lớp; nhãn "khô – ấm – chắn gió"

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-3-LOP | 0,0,100,100 |  |  |  |
| e1 | chữ "khô, ấm, chắn gió" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Khỉ mặc lần lượt 3 lớp; nhãn "khô – ấm – chắn gió"

**S07-03-c** · span [0.667, 1.0] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Khỉ mặc lần lượt 3 lớp; nhãn "khô – ấm – chắn gió"

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-3-LOP | 0,0,100,100 |  |  |  |
| e1 | chữ "khô, ấm, chắn gió" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |
| ⭐ e7 | A-KHI-NGAU | 75,50,20,35.6 | pop @0.05 0.4s | bob |  |

🔊 pop ← e7.enter

*Ghi chú:* Khỉ mặc lần lượt 3 lớp; nhãn "khô – ấm – chắn gió"

### S07-04 — Thay ngay tất và găng tay bị ẩm. Đi xe máy thì che kín gió: áo gió, khẩu trang, găng tay, che kín cổ.

**S07-04-a** · span [0.0, 0.5] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Tóm 4 thủ phạm và biến thành mẹo mặc 3 lớp, giữ khô, che gió, giữ ấm phòng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-XE-CHE | 0,0,100,100 |  |  |  |

*Ghi chú:* Khỉ thay tất; Khỉ đội mũ, khẩu trang, găng trên xe máy

**S07-04-b** · span [0.5, 1.0] · vào: `cut` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Khỉ thay tất; Khỉ đội mũ, khẩu trang, găng trên xe máy

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-XE-CHE | 0,0,100,100 |  |  |  |

*Ghi chú:* Khỉ thay tất; Khỉ đội mũ, khẩu trang, găng trên xe máy

### S07-05 — Trong nhà, bịt khe cửa, trải thảm lên sàn gạch, và giữ ấm một phòng nhỏ thay vì cả căn nhà.

**S07-05-a** · span [0.0, 0.5] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Tóm 4 thủ phạm và biến thành mẹo mặc 3 lớp, giữ khô, che gió, giữ ấm phòng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-PHONG-AM | 0,0,100,100 |  |  |  |
| e1 | chữ "giữ ấm một / phòng nhỏ" (label, 84px, #FFC907) | 6,7,52,22.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Thảm trên sàn gạch, khe cửa được bịt, một phòng nhỏ tỏa sáng ấm

**S07-05-b** · span [0.5, 1.0] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Thảm trên sàn gạch, khe cửa được bịt, một phòng nhỏ tỏa sáng ấm

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-PHONG-AM | 0,0,100,100 |  |  |  |
| e1 | chữ "giữ ấm một / phòng nhỏ" (label, 84px, #FFC907) | 6,7,52,22.2 |  |  |  |

*Ghi chú:* Thảm trên sàn gạch, khe cửa được bịt, một phòng nhỏ tỏa sáng ấm

### S07-06 — *(im lặng)*

**S07-06-a** · span [0, 1] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Tóm 4 thủ phạm và biến thành mẹo mặc 3 lớp, giữ khô, che gió, giữ ấm phòng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-3-LOP | 0,0,100,100 |  |  |  |

*Ghi chú:* Khỉ mặc đủ 3 lớp, giơ ngón cái

## S08 · Kết: câu hỏi mở

### S08-01 — Nhưng khoan. Mùa xuân miền Bắc còn một hiện tượng kỳ lạ hơn nữa: tường nhà đổ mồ hôi, sàn nhà ướt nhẹp dù trời không mưa. Đó là nồm, anh em ruột với cái rét ẩm hôm nay. Vì sao nồm xảy ra?

**S08-01-a** · span [0.0, 0.333] · vào: `crossfade` · camera: `zoom_out` · nền #0B3D91
*Mục đích:* Hứa tập sau về nồm, mời bình luận và đăng ký

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NOM | 0,0,100,100 |  |  |  |
| e1 | chữ "tập sau: nồm" (label, 84px, #FFC907) | 6,7,52,12.2 | pop @0.05 0.4s |  |  |

🔊 pop nhẹ ← e1.enter

*Ghi chú:* Khỉ lau hơi nước đọng trên kính cửa sổ, tường nhà "đổ mồ hôi", sàn ướt

**S08-01-b** · span [0.333, 0.667] · vào: `cut` · camera: `pan_left` · nền #0B3D91
*Mục đích:* Khỉ lau hơi nước đọng trên kính cửa sổ, tường nhà "đổ mồ hôi", sàn ướt

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NOM | 0,0,100,100 |  |  |  |
| e1 | chữ "tập sau: nồm" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Khỉ lau hơi nước đọng trên kính cửa sổ, tường nhà "đổ mồ hôi", sàn ướt

**S08-01-c** · span [0.667, 1.0] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Khỉ lau hơi nước đọng trên kính cửa sổ, tường nhà "đổ mồ hôi", sàn ướt

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NOM | 0,0,100,100 |  |  |  |
| e1 | chữ "tập sau: nồm" (label, 84px, #FFC907) | 6,7,52,12.2 |  |  |  |

*Ghi chú:* Khỉ lau hơi nước đọng trên kính cửa sổ, tường nhà "đổ mồ hôi", sàn ướt

### S08-02 — Khỉ sẽ điều tra trong tập sau!

**S08-02-a** · span [0, 1] · vào: `cut` · camera: `pan_right` · nền #0B3D91
*Mục đích:* Hứa tập sau về nồm, mời bình luận và đăng ký

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NOM | 0,0,100,100 |  |  |  |

*Ghi chú:* Khỉ cầm kính lúp, nhãn tập sau

### S08-03 — Còn bạn, bạn đã từng thấy rét ở đâu buốt nhất? Bình luận cho Khỉ biết nhé. Đăng ký kênh để Khỉ khám phá cùng bạn thêm nhiều hiện tượng khoa học. Hẹn gặp lại!

**S08-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0078E0
*Mục đích:* Cảm ơn người xem, mời bình luận và đăng ký kênh

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e4 | A-KHI-LOGO | 8,14,20,35.6 | scale_in @0 0.4s |  |  |
| e3 | chữ "Cảm ơn bạn / đã xem!" (title, 96px, #FFC907) | 32,18,44,25 | fade @0 0.3s |  |  |
| e6 | chữ "Bạn thấy rét ở đâu buốt nhất?" (label, 56px, #FFFFFF) | 32,46,50,8.2 | fade @0.1 0.3s |  |  |
| ⭐ e1 | A-NUT-DANG-KY | 32,60,22,11 | pop @0.25 0.4s | pulse |  |
| e7 | A-KHI-VUI | 76,48,18,32 | pop @0.1 0.4s | bob |  |
| e5 | chữ "Giọng đọc tạo bằng AI" (label, 30px, #FFFFFF) | 6,94,40,4.3 | fade @0 0.3s |  |  |

🔊 click ← e1.enter

*Ghi chú:* Màn kết: logo, cảm ơn, câu hỏi bình luận, nút ĐĂNG KÝ, Khỉ vui mừng, nhãn AI sát mép dưới.
