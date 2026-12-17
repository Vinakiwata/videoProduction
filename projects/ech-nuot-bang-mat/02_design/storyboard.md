# Storyboard — Ếch nuốt mồi bằng chính đôi mắt

> Sinh tự động từ `storyboard.yaml` bằng `python -m vp design view`. Ảnh phác thảo: `storyboard.png`, `frames/`.

- **Bảng màu:** #0078E0, #FFC907, #FFFFFF, #5E270E, #FD8305, #669F2D, #0B3D91
- **Font:** Be Vietnam Pro / Be Vietnam Pro
- **Phong cách:** Minh hoạ phẳng có khối (chuyển màu giữa các màu đã duyệt, đổ sáng), nét tròn. Ếch vẽ giống ếch đồng thật nhìn nghiêng, thân xanh lục có đốm sẫm, bụng kem, mắt lồi to trên đỉnh đầu với mống vàng cam và con ngươi ngang, màng nhĩ tròn, chân sau gập; con dế nâu râu dài. Cách dẫn hình tập này là mặt cắt đầu ếch và phim X quang, khác các tập trước. Hai không gian, bờ ao (trời, mặt ao, lá súng, bờ cỏ) cho con ếch thật, nền xanh đậm cho mặt cắt và sơ đồ. Khung đầu đang chuyển động (mắt tụt xuống rồi trồi lên) và chữ đọc được khi tắt tiếng. Chỉ màu scene_palette; chữ là phần tử chữ thật trên tấm nền; nhãn loạt 'Động vật kỳ lạ

## Thư viện asset

| Mã | Loại | Mô tả | Màu |
|---|---|---|---|
| A-MO | scene | Bờ ao; ếch đồng xanh nhìn nghiêng (đốm sẫm, bụng kem, mắt lồi vàng cam, màng nhĩ tròn) ngậm con dế nâu, hai mắt tụt xuống rồi trồi lên | #0A2A66, #145A9E, #1F7FC4, #2F7A3A, #3E9B4F, #3FA7E0, #5AA84C, #6B4A2E, #7CC36A, #8A5A2B, #8AA6CF, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-MAT-TUT | scene | Cận đầu ếch rất to bên bờ ao, mắt lồi đang tụt xuống, mũi tên trắng chỉ xuống | #0A2A66, #145A9E, #1F7FC4, #2F7A3A, #3E9B4F, #3FA7E0, #5AA84C, #7CC36A, #8AA6CF, #F2D49B, #FF7A2F, #FFFFFF |
| A-NHAM | scene | Bờ ao; ếch nhắm mắt, dấu hỏi cam | #145A9E, #1F7FC4, #2F7A3A, #3E9B4F, #3FA7E0, #5AA84C, #7CC36A, #8AA6CF, #F2D49B, #FF7A2F, #FFFFFF |
| A-MAT-CAT | scene | Nền tối; mặt cắt dọc đầu ếch quay phải, khoang miệng đỏ có con dế, nhãn cầu ép xuống lên con dế, mũi tên cam về phía họng | #0A2A66, #145A9E, #3E9B4F, #5AA84C, #6B4A2E, #7CC36A, #8A5A2B, #8AA6CF, #A8231B, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-RANG | scene | Bờ ao; miệng ếch há to nhìn nghiêng, hàng răng nhỏ trắng ở hàm trên, hàm dưới trơn, lưỡi đỏ | #145A9E, #1F7FC4, #2F7A3A, #3E9B4F, #3FA7E0, #5AA84C, #7CC36A, #8AA6CF, #A8231B, #E0362B, #FFFFFF |
| A-NUOT | scene | Bờ ao; ếch há miệng, con dế nguyên con trôi vào | #0A2A66, #145A9E, #1F7FC4, #2F7A3A, #3E9B4F, #3FA7E0, #5AA84C, #6B4A2E, #7CC36A, #8A5A2B, #8AA6CF, #A8231B, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-LUOI | scene | Nền tối; mặt cắt đầu, lưỡi đỏ đẩy con dế to bị kẹt, dấu chấm than cam | #0A2A66, #145A9E, #3E9B4F, #5AA84C, #6B4A2E, #7CC36A, #8A5A2B, #8AA6CF, #A8231B, #E0362B, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-SO | scene | Nền tối; sọ ếch nhìn từ trên màu kem, hai hốc mắt to rỗng có viền cam nét đứt | #0A2A66, #145A9E, #8AA6CF, #E3BC78, #F2D49B, #FF7A2F |
| A-MANG | scene | Nền tối; mặt cắt đầu, nhãn cầu nằm trên lớp màng mỏng (nét đứt trắng) ngay trên khoang miệng | #0A2A66, #145A9E, #3E9B4F, #5AA84C, #7CC36A, #8AA6CF, #A8231B, #F2D49B, #FF7A2F, #FFFFFF |
| A-CO | scene | Nền tối; mặt cắt đầu, bó cơ đỏ sau mắt co lại kéo nhãn cầu xuống, mũi tên trắng | #0A2A66, #145A9E, #3E9B4F, #5AA84C, #7CC36A, #8AA6CF, #A8231B, #E0362B, #F2D49B, #FF7A2F, #FFFFFF |
| A-XQUANG | scene | Nền tối; khung phim X quang xám, bóng đầu ếch, nhãn cầu trắng ép lên bóng con dế, mũi tên cam về họng | #0A2A66, #145A9E, #5E5E66, #6B4A2E, #8A5A2B, #8AA6CF, #B4B4BC, #E3BC78, #FF7A2F, #FFFFFF |
| A-GIU | scene | Nền tối; mặt cắt đầu, mắt ép giữ con dế, lưỡi đỏ đẩy từ dưới | #0A2A66, #145A9E, #3E9B4F, #5AA84C, #6B4A2E, #7CC36A, #8A5A2B, #8AA6CF, #A8231B, #E0362B, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-MOT-HAI | scene | Bờ ao; ếch nhìn thẳng, mắt trái và mắt phải tụt xuống so le | #0A2A66, #145A9E, #1F7FC4, #2F7A3A, #3E9B4F, #3FA7E0, #5AA84C, #7CC36A, #8AA6CF, #F2D49B, #FF7A2F, #FFFFFF |
| A-HOI | scene | Bờ ao; ếch nuốt dế, mắt tụt, dấu hỏi cam | #0A2A66, #145A9E, #1F7FC4, #2F7A3A, #3E9B4F, #3FA7E0, #5AA84C, #6B4A2E, #7CC36A, #8A5A2B, #8AA6CF, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-SACH | scene | Nền tối; trang sách cũ màu kem có hình con cóc vẽ nét nâu, dấu hỏi cam nhỏ | #0A2A66, #145A9E, #6B4A2E, #8A5A2B, #8AA6CF, #F2D49B, #FF7A2F |
| A-THI-NGHIEM | scene | Nền tối; ếch trên đĩa thí nghiệm, ổ khoá cam bên cạnh mắt | #0A2A66, #145A9E, #2F7A3A, #3E9B4F, #5AA84C, #7CC36A, #8AA6CF, #8C8C94, #B4B4BC, #F2D49B, #FF7A2F, #FFFFFF |
| A-DEM | scene | Nền tối; hai hàng vạch đếm, hàng trên năm vạch xanh, hàng dưới chín vạch cam | #0A2A66, #145A9E, #2F7A3A, #3E9B4F, #5AA84C, #7CC36A, #8AA6CF, #F2D49B, #FF7A2F, #FFFFFF |
| A-NGHIA-DEN | scene | Bờ ao; ếch mắt mở, dế đã biến mất, vài ánh lấp lánh trắng | #0A2A66, #145A9E, #1F7FC4, #2F7A3A, #3E9B4F, #3FA7E0, #5AA84C, #7CC36A, #8AA6CF, #F2D49B, #FF7A2F, #FFFFFF |
| A-QUAN-SAT | scene | Bờ ao; ếch ngậm dế, vòng nét đứt trắng quanh mắt đang tụt | #0A2A66, #145A9E, #1F7FC4, #2F7A3A, #3E9B4F, #3FA7E0, #5AA84C, #6B4A2E, #7CC36A, #8A5A2B, #8AA6CF, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-NGAT | scene | Ngắt nghỉ: mặt ao gợn sóng tròn | #145A9E, #1F7FC4, #2F7A3A, #3E9B4F, #3FA7E0, #5AA84C, #8AA6CF, #FFFFFF |
| A-CU | scene | Teaser: đêm trăng, con cú nâu đậu cành, mặt tròn quay ra sau qua vai, mũi tên vòng nét đứt, dấu hỏi trắng | #0A2A66, #145A9E, #6B4A2E, #8A5A2B, #E3BC78, #F2D49B, #FF7A2F, #FFFFFF |
| A-NUT-THEO-DOI | ui | Nút bo tròn vàng chữ "THEO DÕI" màu tối, tự thiết kế | #5E270E, #FFC907 |
| A-KHI-THAM-HOI | mascot | Khỉ thắc mắc — nhắm mắt cho ngon? | #FFC907, #5E270E, #FD8305 |
| A-KHI-NGAC-NHIEN | mascot | Khỉ ngạc nhiên — giúp thật hay tình cờ? | #FFC907, #5E270E, #FD8305 |
| A-KHI-VUI | mascot | Khỉ vui — ăn bằng mắt là nghĩa đen | #FFC907, #5E270E, #FD8305 |
| A-KHI-LOGO | mascot | Logo tròn Khỉ Khám Phá — cảnh kết | #FFC907, #5E270E, #0078E0, #669F2D |

## S01 · Mở đầu

### S01-01 — Con ếch này đang nuốt con dế, bằng chính đôi mắt của nó.

**S01-01-a** · span [0, 1] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Đảo ngược ngay khung 0, đọc được khi tắt tiếng: ếch nuốt mồi bằng mắt

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-MO | 0,0,100,100 |  |  |  |
| e2 | chữ "nuốt mồi / bằng mắt" (label, 80px, #FFC907) | 7,12,76,12 |  |  |  |
| e9 | chữ "Động vật kỳ lạ #20" (label, 48px, #FFFFFF) | 7,25.5,60,4.2 |  |  |  |

🔊 pop ← e0.enter

*Ghi chú:* Khung móc kiêm ảnh đại diện, ĐANG CHUYỂN ĐỘNG từ khung đầu (mắt tụt xuống rồi trồi lên, máy quay phóng); chữ 80 px nói trọn ý khi tắt tiếng; nhãn loạt.

### S01-02 — Mỗi lần nuốt, hai con mắt tụt hẳn vào trong đầu.

**S01-02-a** · span [0, 1] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Bằng chứng: mắt tụt hẳn vào đầu

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-MAT-TUT | 0,0,100,100 |  |  |  |
| e2 | chữ "mắt tụt / vào đầu" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S01-03 — Nhắm mắt cho ngon miệng à? Không phải.

**S01-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Câu hỏi tu từ: nhắm mắt cho ngon; Khỉ thắc mắc

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NHAM | 0,0,100,100 |  |  |  |
| e2 | chữ "cho ngon?" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| e7 | A-KHI-THAM-HOI | 8,40,22,12.38 | pop @0.2 0.4s |  |  |

🔊 pop ← e7.enter

### S01-04 — Hai nhãn cầu đang ấn xuống, đẩy con mồi vào cổ họng.

**S01-04-a** · span [0, 1] · vào: `zoom_through` · camera: `static` · nền #0B3D91
*Mục đích:* Trả lời sớm: nhãn cầu đẩy con mồi

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-MAT-CAT | 0,0,100,100 |  |  |  |
| e2 | chữ "mắt đẩy / con mồi" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

## S02 · Vì sao cần

### S02-01 — Ếch chỉ có răng nhỏ ở hàm trên, nên không nhai được.

**S02-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Không nhai được: răng nhỏ hàm trên

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-RANG | 0,0,100,100 |  |  |  |
| e2 | chữ "không nhai / được" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S02-02 — Nó phải nuốt chửng cả con mồi.

**S02-02-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Nuốt chửng cả con mồi

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NUOT | 0,0,100,100 |  |  |  |
| e2 | chữ "nuốt chửng" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |

### S02-03 — Lưỡi giúp đẩy, nhưng với con mồi to, lưỡi cần thêm một trợ thủ.

**S02-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Lưỡi cần trợ thủ

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-LUOI | 0,0,100,100 |  |  |  |
| e2 | chữ "lưỡi cần / trợ thủ" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

## S03 · Mắt chui vào miệng

### S03-01 — Bí mật nằm dưới mắt: giữa mắt và miệng ếch gần như không có xương ngăn.

**S03-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Không có xương ngăn giữa mắt và miệng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SO | 0,0,100,100 |  |  |  |
| e2 | chữ "không có / xương ngăn" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S03-02 — Đáy hốc mắt chỉ là một lớp màng mềm, nằm ngay trên vòm miệng.

**S03-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Đáy hốc mắt là màng mềm

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-MANG | 0,0,100,100 |  |  |  |
| e2 | chữ "màng mềm / trên vòm miệng" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S03-03 — Một bó cơ sau mắt co lại, kéo nhãn cầu xuống, lồi vào trong miệng.

**S03-03-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Cơ kéo mắt xuống

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-CO | 0,0,100,100 |  |  |  |
| e2 | chữ "cơ kéo / mắt xuống" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S03-04 — Phim X quang cho thấy mắt chạm vào con mồi và ép nó về phía họng.

**S03-04-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* X quang: mắt ép mồi

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-XQUANG | 0,0,100,100 |  |  |  |
| e2 | chữ "X quang / mắt ép mồi" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S03-05 — Mắt còn giữ chặt con mồi lại, để lưỡi đẩy tiếp vào trong.

**S03-05-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Mắt giữ, lưỡi đẩy

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-GIU | 0,0,100,100 |  |  |  |
| e2 | chữ "mắt giữ, / lưỡi đẩy" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S03-06 — Ếch có thể kéo một mắt, hoặc cả hai mắt cùng lúc.

**S03-06-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Một mắt hay hai mắt

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-MOT-HAI | 0,0,100,100 |  |  |  |
| e2 | chữ "một mắt / hay hai mắt" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

## S04 · Thí nghiệm

### S04-01 — Nhưng mắt có giúp thật, hay chỉ tình cờ?

**S04-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Câu móc giữa video: giúp thật hay tình cờ; Khỉ ngạc nhiên

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HOI | 0,0,100,100 |  |  |  |
| e2 | chữ "giúp thật?" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| e7 | A-KHI-NGAC-NHIEN | 8,40,22,12.38 | pop @0.2 0.4s |  |  |

🔊 pop ← e7.enter

### S04-02 — Từ năm một nghìn chín trăm lẻ sáu, người ta đã tả mắt cóc ấn sâu vào miệng khi nuốt, nhưng chưa ai kiểm chứng.

**S04-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Mô tả từ năm 1906 nhưng chưa ai kiểm chứng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-SACH | 0,0,100,100 |  |  |  |
| e2 | chữ "tả từ / năm 1906" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S04-03 — Năm hai nghìn không trăm lẻ bốn, các nhà khoa học làm cho ếch không kéo mắt xuống được nữa.

**S04-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Thí nghiệm năm 2004

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-THI-NGHIEM | 0,0,100,100 |  |  |  |
| e2 | chữ "thí nghiệm / năm 2004" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S04-04 — Kết quả: ếch phải nuốt gần gấp đôi số lần mới xong một con dế.

**S04-04-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Kết quả: nuốt gần gấp đôi

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-DEM | 0,0,100,100 |  |  |  |
| e2 | chữ "nuốt gần / gấp đôi" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

🔊 pop ← e2.enter

## S05 · Khép và tập sau

### S05-01 — Với ếch, ăn bằng mắt là nghĩa đen.

**S05-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Chi tiết đáng chia sẻ: ăn bằng mắt là nghĩa đen; Khỉ vui

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NGHIA-DEN | 0,0,100,100 |  |  |  |
| e2 | chữ "nghĩa đen!" (label, 72px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| e7 | A-KHI-VUI | 60,40,22,12.38 | pop @0.2 0.4s |  |  |

🔊 pop ← e7.enter

### S05-02 — Lần tới thấy ếch nuốt mồi, hãy nhìn đôi mắt: mỗi lần mắt tụt xuống là một lần nó đang đẩy mồi.

**S05-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Mẹo quan sát kèm lý do

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-QUAN-SAT | 0,0,100,100 |  |  |  |
| e2 | chữ "nhìn mắt / khi ếch nuốt" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S05-03 — *(im lặng)*

**S05-03-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Khoảng ngắt 1 giây trước giới thiệu tập sau

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NGAT | 0,0,100,100 |  |  |  |

### S05-04 — Tập sau: có con vật không đảo mắt được, nên phải quay cả cổ.

**S05-04-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Nối tập sau: con vật không đảo mắt được

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-CU | 0,0,100,100 |  |  |  |
| e2 | chữ "không đảo / mắt được?" (label, 72px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S05-05 — Theo dõi Khỉ Khám Phá để không lỡ tập sau nhé!

**S05-05-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0078E0
*Mục đích:* Theo dõi để không lỡ tập sau

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e4 | A-KHI-LOGO | 17,13,50,28.1 | scale_in @0 0.4s |  |  |
| e3 | chữ "Cảm ơn bạn / đã xem!" (title, 96px, #FFC907) | 7,44,76,14.5 | fade @0 0.3s |  |  |
| ⭐ e1 | A-NUT-THEO-DOI | 19,62,46,9 | pop @0.25 0.4s | pulse |  |

🔊 click ← e1.enter
