# Storyboard — Máy bay nặng 400 tấn sao bay được?

> Sinh tự động từ `storyboard.yaml` bằng `python -m vp design view`. Ảnh phác thảo: `storyboard.png`, `frames/`.

- **Bảng màu:** #0078E0, #FFC907, #FFFFFF, #5E270E, #FD8305, #669F2D, #0B3D91
- **Font:** Be Vietnam Pro / Be Vietnam Pro
- **Phong cách:** Minh hoạ phẳng (flat), nét tròn, bóng đổ nhẹ. Cảnh minh hoạ (kind scene) vẽ như phong cảnh thật bằng màu tự nhiên; icon, chữ, nút, sơ đồ dùng bảng màu Khỉ Khám Phá; khung giải thích nền xanh đậm

## Thư viện asset

| Mã | Loại | Mô tả | Màu |
|---|---|---|---|
| A-DUONG-BANG | scene | Sân bay khung dọc nhìn ngang: trời xanh trong chiếm 64% phía trên (đậm ở đỉnh, nhạt dần xuống chân trời), vài đám mây trắng mỏng, dãy đồi xa xanh xám ở chân trời (64%), thảm cỏ xanh, đường băng xám chạy ngang hết khung ở 66–72% chiều cao với vạch trắng đứt quãng ở giữa (lớp riêng để chạy), đèn biên đường băng vàng nhỏ, cỏ xanh đậm dưới cùng | #1F7FC4, #3FA7E0, #4A98D6, #8AA6CF, #5B7DB1, #7CC36A, #5AA84C, #8C8C94, #5E5E66, #FFFFFF, #FFC907 |
| A-BAU-TROI | scene | Bầu trời cao khung dọc: xanh đậm ở đỉnh nhạt dần, nhiều đám mây trắng ở các độ cao khác nhau (mây xa nhỏ mờ, mây gần to), dải mây bông và đồi xa rất nhỏ ở 8% dưới cùng để gợi độ cao | #1F7FC4, #3FA7E0, #4A98D6, #8AA6CF, #FFFFFF, #5B7DB1 |
| A-MAY-BAY | illustration | Máy bay chở khách thân rộng nhìn ngang, mũi quay sang phải, đứng ngang (bánh hạ): thân trắng dài, dãy cửa sổ xanh, cánh xuôi nhìn nghiêng, hai động cơ treo dưới cánh, đuôi đứng xanh dương — không logo, không chữ hãng; bóng đổ nhẹ dưới bánh | #FFFFFF, #0078E0, #0B3D91, #5E270E |
| A-MAY-BAY-NGOC | illustration | Cùng chiếc máy bay A-MAY-BAY nhưng ngóc mũi lên khoảng 12 độ, bánh vừa rời đất (đang cất cánh), có vệt gió trắng mảnh phía sau | #FFFFFF, #0078E0, #0B3D91 |
| A-MAT-CAT-CANH | diagram | Mặt cắt cánh máy bay (airfoil) lớn ở giữa: mép trước tròn dày, mép sau mỏng nhọn, mặt trên cong hơn mặt dưới, cả cánh chếch lên khoảng 6 độ; màu trắng có viền vàng; một vạch đứt trắng mờ chỉ hướng dây cung; ba mũi tên gió trắng mảnh nằm ngang ở bên trái (luồng gió tới) | #FFFFFF, #FFC907, #5E270E |
| A-DONG-KHI | diagram | Các đường dòng khí xanh dương nhạt chạy từ trái sang, ôm sát mặt trên và mặt dưới cánh rồi cùng chúc xuống phía sau mép sau cánh (khí bị bẻ xuống); có chấm sáng chạy dọc đường để thấy khí đang chảy; khớp đúng hình cánh A-MAT-CAT-CANH khi chồng cùng ô | #0078E0, #FFFFFF |
| A-KHI-XUONG | diagram | Mũi tên lớn màu xanh dương viền trắng chỉ thẳng xuống — khối không khí bị cánh đẩy xuống | #0078E0, #FFFFFF |
| A-LUC-NANG | diagram | Mũi tên lớn màu vàng viền trắng chỉ thẳng lên — lực nâng (không chữ trong hình) | #FFC907, #FFFFFF |
| A-AP-SUAT | diagram | Các hạt khí quanh mặt cắt cánh: phía trên cánh là vệt dài mảnh chạy nhanh (thưa, kéo dài), phía dưới cánh là chấm ngắn chạy chậm; khớp hình cánh khi chồng cùng ô với A-MAT-CAT-CANH | #FFFFFF, #0078E0 |
| A-MUI-TEN-EP | diagram | Hàng 7 mũi tên vàng nhỏ cùng chỉ lên, xếp dưới mặt cánh — chênh áp suất ép cánh đi lên | #FFC907 |
| A-NANG-1X | diagram | Cột so sánh trái: máy bay nhỏ nhìn ngang ở đáy, phía trên là mũi tên vàng chỉ lên NGẮN (1 phần) — tốc độ thường | #FFFFFF, #FFC907, #0078E0 |
| A-NANG-4X | diagram | Cột so sánh phải: máy bay nhỏ giống A-NANG-1X có vệt gió phía sau (nhanh gấp đôi), phía trên là mũi tên vàng chỉ lên dài GẤP BỐN mũi tên bên trái, có 4 vạch chia | #FFFFFF, #FFC907, #0078E0 |
| A-DONG-HO | icon | Đồng hồ tốc độ tròn: mặt xanh đậm, cung vạch chia trắng, phần cung cuối màu cam, kim vàng chỉ gần cuối cung (rất nhanh); không số trong hình | #0B3D91, #FFFFFF, #FD8305, #FFC907 |
| A-MAY-BAY-TREN | illustration | Máy bay nhìn từ trên xuống, mũi hướng lên trên: thân trắng, hai cánh xuôi lớn tô vàng trong suốt để nhấn diện tích cánh, bốn động cơ, đuôi ngang nhỏ; một ô vuông nhỏ viền trắng đánh dấu trên cánh phải | #FFFFFF, #FFC907, #0078E0, #5E270E |
| A-O-TA | icon | Ô vuông viền vàng (một mét vuông cánh) phóng to, bên trong là quả tạ khối nâu gỗ có quai — gánh nặng của mỗi mét vuông; không chữ trong hình | #FFC907, #5E270E, #FFFFFF |
| A-DONG-CO | diagram | Động cơ phản lực nhìn ngang treo dưới một đoạn cánh, miệng hút gió bên phải, luồng khí phụt trắng chạy ra phía sau (sang trái) thành các vệt; quạt xoắn nhìn thấy ở miệng | #FFFFFF, #0078E0, #0B3D91, #5E270E |
| A-LUC-DAY | diagram | Mũi tên ngang lớn màu cam viền trắng chỉ sang phải (về phía trước) — lực đẩy của động cơ | #FD8305, #FFFFFF |
| A-BON-LUC | diagram | Máy bay nhỏ nhìn ngang mũi sang phải ở giữa, bốn mũi tên lực: vàng dài chỉ lên (nâng), nâu chỉ xuống ngắn hơn (trọng lượng), cam chỉ sang phải (đẩy), trắng mảnh chỉ sang trái (cản) — mũi tên nâng dài hơn mũi tên trọng lượng | #FFFFFF, #FFC907, #5E270E, #FD8305 |
| A-NUT-DANG-KY | ui | Nút bo tròn lớn màu vàng, chữ "ĐĂNG KÝ" màu tối đậm ở giữa, tự thiết kế — không dùng logo YouTube | #FFC907, #5E270E |
| A-KHI-THAC-MAC | mascot | Khỉ chống cằm thắc mắc, có dấu hỏi xanh — nêu câu hỏi mở đầu | #FFC907, #5E270E, #0078E0 |
| A-KHI-NGAC-NHIEN | mascot | Khỉ ôm má ngạc nhiên, dấu chấm than cam — lúc biết động cơ không nâng máy bay | #FFC907, #5E270E, #FD8305 |
| A-KHI-VUI | mascot | Khỉ reo vui giơ tay — lúc tóm lại "nhấc bổng bốn trăm tấn" | #FFC907, #5E270E, #FD8305 |
| A-KHI-LOGO | mascot | Logo tròn Khỉ Khám Phá có bảng tên gỗ — cảnh kết | #FFC907, #5E270E, #0078E0, #669F2D |

## S01 · Móc

### S01-00 — *(im lặng)*

**S01-00-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Ảnh bìa — nêu thẳng câu hỏi trên cảnh máy bay đang cất cánh, cũng là ảnh bìa Shorts/TikTok

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | A-DUONG-BANG | 0,0,100,100 |  |  |  |
| ⭐ e2 | chữ "Máy bay / 400 tấn / sao bay được?" (title, 84px, #FFC907) | 7,12,76,21 |  |  |  |
| e4 | A-MAY-BAY-NGOC | 6,34,70,22 |  |  |  |
| e3 | A-KHI-THAC-MAC | 56,57,28,15.75 |  |  |  |

🔊 whoosh nhẹ ← e2.enter

*Ghi chú:* Khung tĩnh, mọi phần tử hiện đủ ngay khung 0 để làm ảnh bìa. Máy bay ngóc mũi đang rời đường băng giữa trời xanh; Khỉ thắc mắc ở cỏ góc phải dưới, ngước nhìn máy bay. Tiếng whoosh nhẹ ở khung 0 để móc người lướt.

### S01-01 — Một chiếc máy bay chở khách cỡ lớn nặng tới bốn trăm tấn. Vậy mà nó vẫn bay lên được. Vì sao vậy?

**S01-01-a** · span [0, 0.57] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Cho thấy cái nặng — máy bay chở khách cỡ lớn nặng tới bốn trăm tấn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | A-DUONG-BANG | 0,0,100,100 |  | shimmer |  |
| ⭐ e2 | A-MAY-BAY | 6,51,70,15.5 | slide_right @0 0.6s |  |  |
| e3 | chữ "400 tấn" (number, 120px, #FFC907) | 9,21,66,10 | pop @0.68 0.4s |  |  |

🔊 pop ← e3.enter

*Ghi chú:* Máy bay lăn vào từ trái, bánh chạm đường băng (đường băng ở 66–72% của cảnh). Con số "400 tấn" to, bật lên phía trên thân đúng lúc đọc "bốn trăm tấn".

**S01-01-b** · span [0.57, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Nghịch lý — nặng như vậy mà vẫn bay lên được

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | A-DUONG-BANG | 0,0,100,100 |  | shimmer |  |
| ⭐ e2 | A-MAY-BAY-NGOC | 6,34,70,22 | slide_up @0 0.8s |  |  |
| e5 | chữ "400 tấn" (number, 120px, #FFC907) | 9,21,66,10 |  |  |  |
| e3 | chữ "Vì sao vậy?" (label, 72px, #FFC907) | 7,12,60,6.5 | fade @0.1 0.3s |  |  |
| e4 | A-KHI-THAC-MAC | 56,57,28,15.75 | pop @0.68 0.4s |  |  |

*Ghi chú:* Cùng góc nhìn: máy bay ngóc mũi, bánh rời đường băng, bay lên. Khỉ thắc mắc bật ở góc phải dưới đúng "Vì sao vậy?" (lần phản ứng 1).

## S02 · Cánh bẻ dòng khí xuống

### S02-01 — Bí mật nằm ở đôi cánh. Cánh hơi cong và chếch lên một chút so với luồng gió.

**S02-01-a** · span [0, 1] · vào: `zoom_through` · camera: `static` · nền #0B3D91
*Mục đích:* Bí mật ở đôi cánh — mặt cắt cánh hơi cong và chếch lên so với luồng gió

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | chữ "cánh cong, chếch lên" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.33 0.3s |  |  |
| ⭐ e2 | A-MAT-CAT-CANH | 6,36,78,22 | scale_in @0 0.6s |  |  |

*Ghi chú:* Phóng xuyên vào cánh máy bay rồi hiện mặt cắt cánh lớn giữa khung. Mép trước tròn ở trái, mép sau nhọn ở phải, cánh chếch lên ~6°; ba mũi tên gió mảnh từ trái tới.

### S02-02 — Khi máy bay lao nhanh, cánh bẻ luồng không khí đi xuống.

**S02-02-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Khi máy bay lao nhanh, cánh bẻ luồng không khí đi xuống

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | chữ "cánh cong, chếch lên" (label, 64px, #FFC907) | 7,12,76,6 |  |  |  |
| e2 | A-MAT-CAT-CANH | 6,36,78,22 |  |  |  |
| ⭐ e3 | A-DONG-KHI | 6,36,78,22 | draw @0.3 0.8s |  |  |
| e4 | A-KHI-XUONG | 62,51,14,15 | slide_down @0.72 0.4s |  |  |

🔊 whoosh nhẹ ← e3.enter

*Ghi chú:* Đường dòng khí vẽ dần từ trái sang ôm quanh cánh rồi chúc xuống sau mép sau (đúng "cánh bẻ"); mũi tên xanh lớn chỉ xuống trượt vào dưới mép sau cánh đúng "đi xuống".

### S02-03 — Cánh đẩy không khí xuống, thì không khí đẩy ngược cánh lên. Đó là lực nâng.

**S02-03-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Cánh đẩy khí xuống thì khí đẩy cánh lên — đó là lực nâng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-MAT-CAT-CANH | 6,36,78,22 |  |  |  |
| e3 | A-DONG-KHI | 6,36,78,22 |  |  |  |
| e4 | A-KHI-XUONG | 62,51,14,15 |  | bob |  |
| ⭐ e5 | A-LUC-NANG | 26,16,16,28 | grow @0.5 0.5s |  |  |
| e6 | chữ "lực nâng" (label, 72px, #FFC907) | 45,20,38,6.5 | pop @0.5 0.4s |  |  |

🔊 pop ← e5.enter

*Ghi chú:* Mũi tên vàng mọc lên từ giữa cánh đúng "đẩy ngược cánh lên", đối xứng với mũi tên xanh chỉ xuống sau cánh (cặp lực ngược chiều). Nhãn "lực nâng" bật bên phải mũi tên đúng "Đó là lực nâng". Bỏ nhãn trên cùng để mũi tên có chỗ.

## S03 · Chênh lệch áp suất

### S03-01 — Cùng lúc đó, không khí trên cánh chạy nhanh hơn, áp suất thấp hơn phía dưới cánh.

**S03-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Cùng lúc, khí trên cánh chạy nhanh hơn — áp suất trên thấp hơn dưới

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-MAT-CAT-CANH | 6,36,78,22 |  |  |  |
| ⭐ e3 | A-AP-SUAT | 6,36,78,22 | fade @0.1 0.5s |  |  |
| e4 | chữ "áp suất thấp" (label, 56px, #FFC907) | 43,28,41,6 | fade @0.58 0.3s |  |  |
| e5 | chữ "áp suất cao" (label, 64px, #FFFFFF) | 18,67,54,6 | fade @0.8 0.3s |  |  |

*Ghi chú:* Chuyển mờ sang cách nhìn thứ hai: cùng mặt cắt cánh, vệt khí trên chạy nhanh (dài), chấm dưới chạy chậm. Nhãn "áp suất thấp" trên cánh, "áp suất cao" dưới cánh theo đúng thứ tự lời.

### S03-02 — Chênh lệch áp suất ấy ép cánh đi lên. Hai cách nhìn, cùng một lực nâng.

**S03-02-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Chênh áp suất ép cánh lên — hai cách nhìn, cùng một lực nâng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-MAT-CAT-CANH | 6,36,78,22 |  |  |  |
| e3 | A-AP-SUAT | 6,36,78,22 |  |  |  |
| e4 | chữ "áp suất thấp" (label, 56px, #FFC907) | 43,28,41,6 |  |  |  |
| e5 | chữ "áp suất cao" (label, 64px, #FFFFFF) | 18,67,54,6 |  |  |  |
| e6 | A-MUI-TEN-EP | 18,51,54,7 | grow @0.08 0.5s |  |  |
| ⭐ e7 | A-LUC-NANG | 26,16,16,28 | grow @0.72 0.5s |  |  |
| e8 | chữ "cùng một / lực nâng" (label, 64px, #FFC907) | 45,16,38,10 | fade @0.55 0.3s |  |  |

*Ghi chú:* Hàng mũi tên vàng nhỏ mọc từ dưới ép lên mặt cánh (thay nhãn "áp suất cao"); rồi mũi tên lực nâng quen thuộc của S02-03 mọc lại đúng chỗ cũ, cho thấy hai cách nhìn là một lực. Nhãn "áp suất thấp" chuyển trái để nhường chỗ cho mũi tên.

### S03-03 — *(im lặng)*

**S03-03-a** · span [0, 1] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Giữ hình lực nâng để ý kịp ngấm

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-MAT-CAT-CANH | 6,36,78,22 |  |  |  |
| e3 | A-AP-SUAT | 6,36,78,22 |  |  |  |
| e4 | chữ "áp suất thấp" (label, 56px, #FFC907) | 43,28,41,6 |  |  |  |
| e5 | chữ "áp suất cao" (label, 64px, #FFFFFF) | 18,67,54,6 |  |  |  |
| e6 | A-MUI-TEN-EP | 18,51,54,7 |  |  |  |
| ⭐ e7 | A-LUC-NANG | 26,16,16,28 |  | pulse |  |
| e8 | chữ "cùng một / lực nâng" (label, 64px, #FFC907) | 45,16,38,10 |  |  |  |

*Ghi chú:* Khoảng lặng 0,6 giây: camera tiến rất nhẹ, mũi tên lực nâng đập nhẹ.

## S04 · Tốc độ và diện tích cánh

### S04-01 — Lực nâng tăng rất nhanh theo tốc độ. Nhanh gấp đôi, lực nâng gấp bốn.

**S04-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Lực nâng tăng rất nhanh theo tốc độ — nhanh gấp đôi, nâng gấp bốn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | chữ "nhanh x2, nâng x4" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.35 0.3s |  |  |
| e2 | A-NANG-1X | 10,22,30,45 | grow @0.05 0.5s |  |  |
| ⭐ e3 | A-NANG-4X | 48,22,30,45 | grow @0.45 0.6s |  |  |
| e4 | chữ "tốc độ x1" (label, 48px, #FFFFFF) | 8,68.5,34,5 | fade @0.1 0.3s |  |  |
| e5 | chữ "tốc độ x2" (label, 48px, #FFFFFF) | 46,68.5,34,5 | fade @0.45 0.3s |  |  |

*Ghi chú:* Hai cột đứng cạnh nhau: trái máy bay nhỏ + mũi tên vàng ngắn, phải máy bay có vệt gió + mũi tên dài gấp bốn (có 4 vạch). Cột phải mọc lên đúng "Nhanh gấp đôi, lực nâng gấp bốn".

### S04-02 — Vì thế, máy bay phải chạy đà tới khoảng ba trăm ki lô mét mỗi giờ mới cất cánh.

**S04-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Vì thế máy bay phải chạy đà tới khoảng 300 km/h mới cất cánh

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | A-DUONG-BANG | 0,0,100,100 |  | shimmer |  |
| ⭐ e2 | A-MAY-BAY | 6,51,70,15.5 | slide_right @0 0.7s |  |  |
| e3 | A-DONG-HO | 56,13,26,14.6 | pop @0.3 0.4s |  |  |
| e4 | chữ "gần 300 km/h" (number, 64px, #FFC907) | 31,29,48,6 | pop @0.52 0.4s |  |  |

🔊 whoosh nhẹ ← e2.enter

*Ghi chú:* Máy bay lao vào từ trái trên đường băng; vạch giữa đường băng chạy liên tục sang trái (chuyển động lớp của cảnh) để thấy đang chạy đà. Đồng hồ tốc độ góc phải trên, kim gần cuối cung; số "~300 km/h" bật đúng "ba trăm".

### S04-03 — Cánh lại rộng hơn năm trăm mét vuông, mỗi mét vuông gánh hơn bảy trăm ki lô gam.

**S04-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Cánh rộng hơn 500 m² — mỗi mét vuông gánh hơn 700 kg

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | chữ "cánh hơn 500 m²" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.15 0.3s |  |  |
| e2 | A-MAY-BAY-TREN | 8,19,76,34 | scale_in @0 0.5s |  |  |
| ⭐ e3 | A-O-TA | 31,54,26,11.7 | drop @0.38 0.4s |  |  |
| e4 | chữ "1 m² gánh 700 kg" (label, 64px, #FFFFFF) | 7,67,76,6 | fade @0.38 0.3s |  |  |

*Ghi chú:* Máy bay nhìn từ trên, cánh tô vàng nhấn diện tích. Ô một mét vuông với quả tạ rơi xuống dưới máy bay đúng "mỗi mét vuông gánh"; nhãn "1 m² gánh 700 kg" ngay sau.

## S05 · Động cơ và tóm lại

### S05-01 — Còn động cơ? Chúng không nâng máy bay, mà đẩy nó lao tới cho đủ nhanh.

**S05-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Động cơ không nâng máy bay — chỉ đẩy nó lao tới cho đủ nhanh

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | chữ "động cơ chỉ đẩy tới" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.3 0.3s |  |  |
| ⭐ e2 | A-DONG-CO | 6,25,54,20 | scale_in @0 0.5s |  |  |
| e3 | A-LUC-DAY | 60,30,24,10.1 | slide_left @0.6 0.4s |  |  |
| e4 | A-KHI-NGAC-NHIEN | 30,50,36,20.3 | pop @0.27 0.4s |  |  |

*Ghi chú:* Động cơ dưới đoạn cánh, khí phụt chạy ra sau (trái). Khỉ ngạc nhiên bật ngay "Chúng không nâng máy bay" (lần phản ứng 2). Mũi tên cam nằm ngang chỉ về phía trước đúng "đẩy nó lao tới".

### S05-02 — Tóm lại, cánh bẻ dòng khí xuống; bay đủ nhanh, cánh đủ rộng là nhấc bổng được bốn trăm tấn!

**S05-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Tóm lại — cánh bẻ khí xuống, đủ nhanh và cánh đủ rộng thì nhấc được 400 tấn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | A-BAU-TROI | 0,0,100,100 |  | shimmer |  |
| ⭐ e2 | A-BON-LUC | 10,22,64,30 | scale_in @0.05 0.6s |  |  |
| e3 | chữ "Cánh + tốc độ = bay!" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.3 0.3s |  |  |
| e4 | A-KHI-VUI | 44,54,38,21.4 | pop @0.72 0.4s | bob |  |

🔊 pop ← e4.enter

*Ghi chú:* Máy bay giữa trời với bốn mũi tên lực, mũi tên nâng dài hơn mũi tên trọng lượng. Khỉ reo vui bật đúng "nhấc bổng được bốn trăm tấn" (lần phản ứng 3).

### S05-03 — Đăng ký kênh để Khỉ khám phá cùng bạn thêm nhiều hiện tượng khoa học nhé!

**S05-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0078E0
*Mục đích:* Cảm ơn người xem và mời đăng ký kênh — logo kênh để nhớ tên

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e4 | A-KHI-LOGO | 17,13,50,28.1 | scale_in @0 0.4s |  |  |
| e3 | chữ "Cảm ơn bạn / đã xem!" (title, 96px, #FFC907) | 7,44,76,14.5 | fade @0.1 0.3s |  |  |
| ⭐ e1 | A-NUT-DANG-KY | 19,62,46,9 | pop @0.35 0.4s | pulse |  |
| e5 | chữ "Giọng đọc tạo bằng AI" (label, 30px, #FFFFFF) | 7,96,76,2.6 | fade @0.1 0.3s |  |  |

🔊 click ← e1.enter
