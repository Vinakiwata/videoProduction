# Storyboard — Máy bay nặng 400 tấn sao bay được?

> Sinh tự động từ `storyboard.yaml` bằng `python -m vp design view`. Ảnh phác thảo: `storyboard.png`, `frames/`.

- **Bảng màu:** #0078E0, #FFC907, #FFFFFF, #5E270E, #FD8305, #669F2D, #0B3D91
- **Font:** Be Vietnam Pro / Be Vietnam Pro
- **Phong cách:** Minh hoạ phẳng (flat), nét tròn, bóng đổ nhẹ. Cảnh minh hoạ (kind scene) vẽ như phong cảnh thật bằng màu tự nhiên; icon, chữ, nút, sơ đồ dùng bảng màu Khỉ Khám Phá; khung giải thích nền xanh đậm

## Thư viện asset

| Mã | Loại | Mô tả | Màu |
|---|---|---|---|
| A-DUONG-BANG | scene | Sân bay khung dọc nhìn ngang: trời xanh trong (đậm ở đỉnh, nhạt dần về chân trời 64%), mây trắng mỏng; xa xa nhà ga có kính xanh và tháp điều khiển nhỏ, dãy đồi xanh xám; thảm cỏ, đường băng xám chạy ngang ở 66–72% với vạch trắng giữa đường (lớp riêng trôi sang trái), đèn biên vàng, cỏ đậm dưới cùng | #1F7FC4, #3FA7E0, #4A98D6, #8AA6CF, #5B7DB1, #7CC36A, #5AA84C, #8C8C94, #5E5E66, #B4B4BC, #145A9E, #FFFFFF, #FFC907 |
| A-BAU-TROI | scene | Bầu trời cao khung dọc: xanh đậm ở đỉnh nhạt dần, nhiều đám mây trắng ở các độ cao (mây xa nhỏ mờ, mây gần to, trôi chậm), biển mây và đồi rất xa ở 8% dưới cùng để gợi độ cao | #1F7FC4, #3FA7E0, #4A98D6, #8AA6CF, #FFFFFF, #5B7DB1 |
| A-DUONG-PHO | scene | Con đường ngoại ô khung dọc nhìn ngang: trời xanh, mây, dãy nhà thấp và hàng cây xanh phía xa ở 40–58%, vỉa hè xám nhạt, mặt đường nhựa xám ở 60–74% với vạch trắng đứt quãng ở giữa (lớp riêng trôi sang trái — ô tô đang chạy sang phải), cỏ và hàng rào thấp dưới cùng | #1F7FC4, #3FA7E0, #4A98D6, #8AA6CF, #5B7DB1, #7CC36A, #5AA84C, #3E9B4F, #2F7A3A, #8A5A2B, #8C8C94, #5E5E66, #B4B4BC, #E3BC78, #FFFFFF |
| A-SONG-NUOC | scene | Hồ nước rộng khung dọc: trời xanh, bờ xa có hàng cây và đồi ở 40–50%, mặt nước xanh từ 50% xuống dưới, các gợn sóng trắng mảnh trôi chậm (lớp riêng), lau sậy xanh ở góc dưới | #1F7FC4, #3FA7E0, #4A98D6, #8AA6CF, #5B7DB1, #7CC36A, #5AA84C, #3E9B4F, #2F7A3A, #145A9E, #0A2A66, #FFFFFF, #E3BC78 |
| A-MAY-BAY | illustration | Máy bay chở khách thân rộng nhìn ngang, mũi quay sang phải, đứng trên bánh: thân trắng dài có viền xanh đậm mảnh, dãy cửa sổ xanh, 3 cửa ra vào có viền, buồng lái xanh đậm, cánh xuôi nhìn nghiêng có cánh tà gấp gọn, hai động cơ treo dưới cánh (quạt xanh ở miệng), đuôi đứng xanh dương có sọc trắng, đèn đỏ/vàng nhỏ ở đuôi — không logo, không chữ hãng; bóng đổ dưới bánh | #FFFFFF, #0078E0, #0B3D91, #5E270E |
| A-MAY-BAY-NGOC | illustration | Cùng chiếc máy bay A-MAY-BAY ngóc mũi lên khoảng 12 độ, bánh vừa rời đất, vệt gió trắng mảnh phía sau | #FFFFFF, #0078E0, #0B3D91 |
| A-BAI-O-TO | diagram | Khối hơn 300 chiếc ô tô con nhỏ nhìn ngang xếp thành 15 hàng × 20 cột (xanh dương, kính trắng), hiện dần từng hàng — để cảm được 400 tấn nặng thế nào | #0078E0, #FFFFFF, #0B3D91 |
| A-HIEU-LAM | diagram | Trên mặt cắt cánh: hai hạt khí (vàng đi đường trên dài hơn, trắng đi đường dưới) xuất phát cùng lúc ở mép trước, hai đường đứt chạy tới mép sau và chụm lại ở đó, có dấu hỏi trắng — minh hoạ lời giải thích sai phổ biến; khớp hình cánh khi chồng cùng ô | #FFC907, #FFFFFF, #0078E0 |
| A-SAI-X | diagram | Dấu X lớn màu cam viền trắng đặt đúng chỗ hai đường đứt chụm lại ở mép sau cánh — 'không gặp nhau' | #FD8305, #FFFFFF |
| A-THUC-TE | diagram | Trên mặt cắt cánh: hạt vàng đã tới mép sau (vệt đi qua dài, chạy nhanh) trong khi hạt trắng dưới cánh mới đi được nửa đường; khớp hình cánh khi chồng cùng ô | #FFC907, #FFFFFF, #0078E0 |
| A-MAY-BAY-GIUA | illustration | Máy bay nhìn ngang mũi sang phải đang bay (bánh đã thu), cỡ vừa, để gắn mũi tên lực ở trên và dưới | #FFFFFF, #0078E0, #0B3D91 |
| A-NANG-HOI | diagram | Mũi tên vàng lớn chỉ thẳng lên, viền trắng, giữa thân có dấu hỏi trắng to (vẽ bằng nét, không chữ) — lực nâng cần tìm | #FFC907, #FFFFFF |
| A-TRONG-LUONG | diagram | Mũi tên nâu gỗ lớn chỉ thẳng xuống, viền trắng, dài bằng mũi tên A-NANG-HOI — sức nặng | #5E270E, #FFFFFF |
| A-O-TO | illustration | Ô tô con nhìn ngang mũi sang phải (xanh dương, không logo), kính xanh nhạt, bánh xe xám có vành; từ cửa sổ trước một cánh tay áo vàng chìa ra, bàn tay mở nghiêng lên; vệt gió trắng thổi ngược qua bàn tay; bóng đổ dưới xe | #0078E0, #FFFFFF, #0B3D91, #FFC907 |
| A-BAN-TAY | illustration | Cận cảnh bàn tay mở (màu da vẽ bằng vàng nhạt bảng màu kênh, viền nâu) chìa từ tay áo vàng ở bên trái, lòng bàn tay nghiêng lên khoảng 15 độ; các đường gió trắng từ trái tới, đập vào lòng bàn tay rồi lệch xuống phía sau (chấm sáng chạy dọc đường gió) | #FFC907, #5E270E, #FFFFFF, #0078E0 |
| A-DAY-TAY | diagram | Mũi tên vàng chỉ thẳng lên, viền trắng — gió đẩy bàn tay lên | #FFC907, #FFFFFF |
| A-MAT-CAT-CANH | diagram | Mặt cắt cánh máy bay (airfoil) lớn ở giữa: mép trước tròn dày, mép sau mỏng nhọn, mặt trên cong hơn mặt dưới, cả cánh chếch lên khoảng 6 độ; màu trắng có viền vàng; vạch đứt chỉ dây cung; ba mũi tên gió trắng mảnh bên trái đẩy nhẹ qua lại theo chiều gió | #FFFFFF, #FFC907, #5E270E |
| A-DONG-KHI | diagram | Các đường dòng khí trắng mờ chạy từ trái sang, ôm sát mặt trên và mặt dưới cánh rồi cùng chúc xuống phía sau mép sau; chấm sáng chạy dọc đường; khớp đúng hình cánh A-MAT-CAT-CANH khi chồng cùng ô | #FFFFFF, #0078E0 |
| A-KHI-XUONG | diagram | Mũi tên lớn màu xanh dương viền trắng chỉ thẳng xuống — khối không khí bị cánh đẩy xuống | #0078E0, #FFFFFF |
| A-LUC-NANG | diagram | Mũi tên lớn màu vàng viền trắng chỉ thẳng lên, đáy chạm mặt trên cánh — lực nâng | #FFC907, #FFFFFF |
| A-THUYEN | illustration | Thuyền gỗ nhỏ nhìn ngang mũi sang phải nổi trên mặt nước, mái chèo dài nhúng xuống nước ở phía sau đuôi, mái chèo gạt qua lại; bọt nước trắng và gợn sóng phía sau mái chèo; không có người (chỉ thuyền và mái chèo) | #5E270E, #FD8305, #FFFFFF, #0078E0 |
| A-NUOC-RA-SAU | diagram | Mũi tên xanh dương ngang chỉ sang TRÁI (ra sau thuyền), viền trắng — nước bị đẩy ra sau | #0078E0, #FFFFFF |
| A-THUYEN-TOI | diagram | Mũi tên vàng ngang chỉ sang PHẢI (về phía trước), viền trắng — nước đẩy thuyền tiến tới | #FFC907, #FFFFFF |
| A-AP-SUAT | diagram | Các hạt khí quanh mặt cắt cánh: trên cánh hạt chạy nhanh, dưới cánh hạt chạy chậm (cùng khoảng cách hạt) trên các đường dẫn mờ; khớp hình cánh khi chồng cùng ô | #FFFFFF, #0078E0 |
| A-THANH-AP-SUAT | diagram | Cột đo áp suất không khí cao (100%), thân xanh dương nhạt dần có vạch chia trắng, đỉnh có một lát mỏng tô vàng bằng 7% chiều cao với dấu ngoặc trắng chỉ vào lát đó | #0078E0, #FFFFFF, #FFC907, #0B3D91 |
| A-MAY-BAY-TREN | illustration | Máy bay nhìn từ trên xuống, mũi hướng lên: thân trắng, hai cánh xuôi lớn tô vàng đặc để nhấn diện tích cánh, bốn động cơ, đuôi ngang; một ô vuông nhỏ viền trắng đánh dấu trên cánh phải | #FFFFFF, #FFC907, #0078E0, #5E270E |
| A-O-TA | icon | Ô vuông viền vàng (một mét vuông cánh) phóng to, bên trong là quả tạ khối nâu gỗ có quai, dưới ô có mũi tên vàng nhỏ chỉ lên (được đẩy lên); không chữ trong hình | #FFC907, #5E270E, #FFFFFF |
| A-CAN-BANG | diagram | Máy bay nhìn ngang giữa trời với mũi tên vàng lên (lực nâng) và mũi tên nâu xuống (sức nặng) DÀI BẰNG NHAU, dấu bằng trắng ở giữa hai mũi — cân bằng lực | #FFFFFF, #FFC907, #5E270E, #0078E0 |
| A-PANEL-DONG | diagram | Ô nhỏ bo góc viền trắng: mặt cắt cánh nhỏ với 3 đường dòng chúc xuống sau cánh — cách nhìn 'bẻ dòng khí' | #FFFFFF, #FFC907, #0078E0 |
| A-PANEL-AP | diagram | Ô nhỏ bo góc viền trắng: mặt cắt cánh nhỏ, phía trên dấu trừ (áp suất thấp) phía dưới dấu cộng (áp suất cao) — cách nhìn 'chênh áp suất' | #FFFFFF, #FFC907, #0078E0 |
| A-HOP-NHAT | diagram | Hai đường trắng từ hai ô bên dưới chụm vào giữa, rồi thành một mũi tên vàng lớn chỉ lên — hai cách nhìn, một lực nâng | #FFFFFF, #FFC907 |
| A-NANG-30 | diagram | Cột so sánh trái: ô tô nhỏ nhìn ngang có bàn tay chìa ra, phía trên bàn tay mũi tên vàng NGẮN (1 phần) chỉ lên | #FFFFFF, #FFC907, #0078E0 |
| A-NANG-90 | diagram | Cột so sánh phải: cùng ô tô nhỏ có vệt gió (nhanh hơn), mũi tên vàng chỉ lên dài GẤP CHÍN mũi tên trái, có 8 vạch chia thành 9 phần bằng nhau | #FFFFFF, #FFC907, #0078E0 |
| A-DO-THI | diagram | Đồ thị đơn giản: trục ngang tốc độ, trục dọc lực nâng (mũi tên trắng), đường cong vàng dốc dần lên kiểu parabol, ba chấm trên đường cong ở tốc độ 1-2-3 với vạch chiếu cao 1-4-9 | #FFFFFF, #FFC907, #0078E0 |
| A-DONG-HO | icon | Đồng hồ tốc độ tròn: mặt xanh đậm, cung vạch chia trắng, phần cung cuối màu cam, kim vàng chỉ gần cuối cung; không số trong hình | #0B3D91, #FFFFFF, #FD8305, #FFC907 |
| A-CANH-TA | diagram | Phần cánh tà: một mảnh cánh nhỏ trắng viền vàng nằm sau và hơi thấp hơn mép sau của mặt cắt cánh, chúc xuống khoảng 20 độ — khi trượt ra làm cánh dài và cong hơn; khớp vị trí mép sau của A-MAT-CAT-CANH | #FFFFFF, #FFC907, #5E270E |
| A-THANH-LUC | diagram | Hai thanh đứng cạnh nhau: thanh nâu cao (sức nặng, 100%) và thanh cam thấp (lực đẩy 4 động cơ ≈ 29%), vạch đứt trắng ngang ở mức 1/3 chiều cao để thấy thanh cam chưa tới | #5E270E, #FD8305, #FFFFFF |
| A-DONG-CO | diagram | Động cơ phản lực nhìn ngang treo dưới một đoạn cánh, miệng hút gió bên phải có quạt xoắn, khí phụt trắng chạy ra phía sau (sang trái) | #FFFFFF, #0078E0, #0B3D91, #5E270E |
| A-LUC-DAY | diagram | Mũi tên ngang lớn màu cam viền trắng chỉ sang phải — lực đẩy của động cơ | #FD8305, #FFFFFF |
| A-BON-LUC | diagram | Máy bay nhìn ngang mũi sang phải ở giữa (to, rõ cửa sổ và động cơ), bốn mũi tên lực: vàng dài chỉ lên (nâng), nâu chỉ xuống ngắn hơn (sức nặng), cam chỉ sang phải (đẩy), trắng mảnh chỉ sang trái (cản) | #FFFFFF, #FFC907, #5E270E, #FD8305 |
| A-NUT-DANG-KY | ui | Nút bo tròn lớn màu vàng, chữ "ĐĂNG KÝ" màu tối đậm ở giữa, tự thiết kế — không dùng logo YouTube | #FFC907, #5E270E |
| A-KHI-THAC-MAC | mascot | Khỉ chống cằm thắc mắc, có dấu hỏi xanh — nêu câu hỏi mở đầu | #FFC907, #5E270E, #0078E0 |
| A-KHI-NGAC-NHIEN | mascot | Khỉ ôm má ngạc nhiên, dấu chấm than cam — lúc biết động cơ không nhấc được máy bay | #FFC907, #5E270E, #FD8305 |
| A-KHI-VUI | mascot | Khỉ reo vui giơ tay — lúc tóm lại | #FFC907, #5E270E, #FD8305 |
| A-KHI-LOGO | mascot | Logo tròn Khỉ Khám Phá có bảng tên gỗ — cảnh kết | #FFC907, #5E270E, #0078E0, #669F2D |

## S01 · Đặt vấn đề

### S01-00 — *(im lặng)*

**S01-00-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Ảnh bìa — câu hỏi trên cảnh máy bay đang cất cánh

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | A-DUONG-BANG | 0,0,100,100 |  |  |  |
| ⭐ e2 | chữ "Máy bay / 400 tấn / sao bay được?" (title, 84px, #FFC907) | 7,12,76,21 |  |  |  |
| e4 | A-MAY-BAY-NGOC | 6,34,70,22 |  |  |  |
| e3 | A-KHI-THAC-MAC | 56,57,28,15.75 |  |  |  |

🔊 whoosh nhẹ ← e2.enter

*Ghi chú:* Khung tĩnh, mọi phần tử hiện đủ ngay khung 0 để làm ảnh bìa; whoosh nhẹ ở khung 0.

### S01-01 — Một chiếc máy bay chở khách cỡ lớn cất cánh nặng gần bốn trăm tấn, bằng hơn ba trăm chiếc ô tô con. Vậy mà nó vẫn bay được. Vì sao vậy?

**S01-01-a** · span [0, 0.72] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Cho thấy 400 tấn nặng thế nào: bằng hơn 300 chiếc ô tô con

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | A-DUONG-BANG | 0,0,100,100 |  | shimmer |  |
| e2 | A-MAY-BAY | 6,51,70,15.5 |  |  |  |
| e4 | chữ "400 tấn" (number, 120px, #FFC907) | 9,13,66,10 | pop @0.5 0.4s |  |  |
| ⭐ e3 | A-BAI-O-TO | 12,24,64,19 | grow @0.5 0.8s |  |  |
| e5 | chữ "bằng hơn 300 ô tô" (label, 64px, #FFFFFF) | 7,44,76,6 | fade @0.52 0.3s |  |  |

🔊 pop ← e4.enter

*Ghi chú:* Máy bay đứng trên đường băng; số '400 tấn' bật đúng 'bốn trăm tấn'; khối 300 ô tô nhỏ mọc lên từng hàng phía trên máy bay ngay trước 'hơn ba trăm chiếc ô tô con'.

**S01-01-b** · span [0.72, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Nghịch lý: nặng như vậy mà vẫn bay được

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | A-DUONG-BANG | 0,0,100,100 |  | shimmer |  |
| ⭐ e5 | A-MAY-BAY-NGOC | 6,34,70,22 | slide_up @0 0.8s |  |  |
| e6 | chữ "Vì sao?" (label, 72px, #FFC907) | 7,12,60,6.5 | fade @0.05 0.3s |  |  |
| e7 | A-KHI-THAC-MAC | 56,57,28,15.75 | pop @0.55 0.4s |  |  |

*Ghi chú:* Máy bay ngóc mũi rời đường băng đúng 'Vậy mà nó vẫn bay được'; Khỉ thắc mắc bật đúng 'Vì sao vậy?' (lần phản ứng 1).

### S01-02 — Muốn bay, máy bay cần một lực đẩy lên mạnh bằng sức nặng của nó, gần bốn triệu niu tơn.

**S01-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Biến câu hỏi thành bài toán lực: cần lực nâng bằng sức nặng, gần 4 triệu newton

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | A-BAU-TROI | 0,0,100,100 |  | shimmer |  |
| e2 | A-MAY-BAY-GIUA | 10,37,70,17.5 | slide_right @0 0.6s |  |  |
| ⭐ e3 | A-NANG-HOI | 38,18.5,14,18 | grow @0.33 0.5s |  |  |
| e4 | A-TRONG-LUONG | 38,55,14,20 | slide_down @0.48 0.4s |  |  |
| e5 | chữ "cần 4 triệu N" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.5 0.3s |  |  |

*Ghi chú:* Máy bay bay vào giữa trời; mũi tên vàng có dấu hỏi mọc lên đúng 'lực đẩy lên', mũi tên nâu sức nặng chỉ xuống dài bằng nhau đúng 'sức nặng của nó'.

## S02 · Ví dụ bàn tay

### S02-01 — Hãy thử thò tay ra cửa sổ ô tô đang chạy nhanh.

**S02-01-a** · span [0, 1] · vào: `zoom_through` · camera: `static` · nền #0B3D91
*Mục đích:* Mở ví dụ đời thường: thò tay ra cửa ô tô đang chạy

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | A-DUONG-PHO | 0,0,100,100 |  | shimmer |  |
| ⭐ e2 | A-O-TO | 6,44,76,24 | slide_right @0 0.6s |  |  |

🔊 whoosh nhẹ ← e2.enter

*Ghi chú:* Ô tô chạy vào từ trái trên đường, vạch đường trôi sang trái (đang chạy); bàn tay chìa ra cửa sổ trước, vệt gió thổi ngược.

### S02-02 — Nghiêng lòng bàn tay lên một chút, bạn sẽ thấy tay bị gió đẩy bật lên.

**S02-02-a** · span [0, 1] · vào: `zoom_through` · camera: `static` · nền #0B3D91
*Mục đích:* Bàn tay nghiêng lên bị gió đẩy bật lên — cảm nhận lực nâng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-BAN-TAY | 6,32,78,30 | scale_in @0 0.5s |  |  |
| ⭐ e3 | A-DAY-TAY | 40,16,14,22 | grow @0.75 0.5s |  |  |
| e4 | chữ "tay nghiêng, bị đẩy lên" (label, 64px, #FFC907) | 7,66,76,6 | fade @0.3 0.3s |  |  |

*Ghi chú:* Phóng xuyên vào bàn tay. Gió từ trái đập vào lòng bàn tay nghiêng rồi lệch xuống phía sau (chấm sáng chạy); mũi tên vàng đẩy tay lên đúng 'đẩy bật lên'.

### S02-03 — Cánh máy bay làm đúng việc đó: hơi cong, và chếch lên so với luồng gió.

**S02-03-a** · span [0, 1] · vào: `crossfade` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Cánh máy bay làm đúng việc của bàn tay: hơi cong, chếch lên so với gió

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e2 | A-MAT-CAT-CANH | 6,36,78,22 | scale_in @0 0.6s |  |  |
| e3 | chữ "cánh cong, chếch lên" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.3 0.3s |  |  |

*Ghi chú:* Bàn tay mờ dần thành mặt cắt cánh ở cùng chỗ (cùng hướng nghiêng) để thấy 'đúng việc đó'; camera tiến nhẹ; mũi tên gió đẩy qua lại.

## S03 · Bẻ dòng khí

### S03-01 — Khi lao tới, cánh bẻ luồng không khí chúc xuống phía sau.

**S03-01-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Khi lao tới, cánh bẻ luồng khí chúc xuống phía sau

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-MAT-CAT-CANH | 6,36,78,22 |  |  |  |
| ⭐ e3 | A-DONG-KHI | 6,36,78,22 | draw @0.25 0.8s |  |  |
| e4 | A-KHI-XUONG | 62,51,14,15 | slide_down @0.72 0.4s |  |  |

🔊 whoosh nhẹ ← e3.enter

*Ghi chú:* Đường dòng vẽ dần ôm quanh cánh rồi chúc xuống sau mép sau đúng 'cánh bẻ'; mũi tên xanh chỉ xuống dưới mép sau đúng 'chúc xuống'.

### S03-02 — Giống như chèo thuyền: mái chèo đẩy nước ra sau, thì nước đẩy thuyền tiến tới.

**S03-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Ví dụ mái chèo: đẩy nước ra sau thì thuyền tiến tới (định luật 3 Newton)

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | A-SONG-NUOC | 0,0,100,100 |  | shimmer |  |
| ⭐ e2 | A-THUYEN | 8,40,70,20 | slide_right @0 0.6s |  |  |
| e3 | A-NUOC-RA-SAU | 8,60,26,7 | slide_left @0.4 0.4s |  |  |
| e4 | A-THUYEN-TOI | 56,32,26,7 | slide_right @0.78 0.4s |  |  |
| e5 | chữ "đẩy ra sau, tiến tới" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.3 0.3s |  |  |

*Ghi chú:* Thuyền trên hồ, mái chèo gạt nước ở đuôi; mũi tên xanh nước bị đẩy ra sau (trái) đúng 'đẩy nước ra sau', mũi tên vàng thuyền tiến tới (phải) đúng 'đẩy thuyền tiến tới'.

### S03-03 — Cánh đẩy không khí xuống, thì không khí đẩy ngược cánh lên. Đó là lực nâng.

**S03-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Cánh đẩy khí xuống thì khí đẩy cánh lên — đó là lực nâng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-MAT-CAT-CANH | 6,36,78,22 |  |  |  |
| e3 | A-DONG-KHI | 6,36,78,22 |  |  |  |
| e4 | A-KHI-XUONG | 62,51,14,15 |  | bob |  |
| ⭐ e5 | A-LUC-NANG | 26,16,16,28 | grow @0.5 0.5s |  |  |
| e6 | chữ "lực nâng" (label, 72px, #FFC907) | 45,20,38,6.5 | pop @0.5 0.4s |  |  |

🔊 pop ← e5.enter

*Ghi chú:* Quay lại cánh: cặp lực ngược chiều — khí xuống (xanh) sau cánh, lực nâng (vàng) mọc từ cánh đúng 'đẩy ngược cánh lên'.

## S04 · Chênh áp suất và phép tính

### S04-01 — Nhìn kỹ hơn, không khí trên cánh chạy nhanh hơn, nên áp suất ở mặt trên thấp hơn mặt dưới.

**S04-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Cách nhìn thứ hai: khí trên cánh chạy nhanh hơn, áp suất trên thấp hơn dưới

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-MAT-CAT-CANH | 6,36,78,22 |  |  |  |
| ⭐ e3 | A-AP-SUAT | 6,36,78,22 | fade @0.08 0.3s |  |  |
| e4 | chữ "trên thấp, dưới cao" (label, 64px, #FFC907) | 7,66,76,6 | fade @0.5 0.3s |  |  |

*Ghi chú:* Hạt trên cánh chạy nhanh, dưới chậm (cùng khoảng cách) đúng 'chạy nhanh hơn'; nhãn hiện đúng 'áp suất ở mặt trên thấp hơn'.

### S04-02 — Nhiều người được dạy rằng: khí trên cánh đi đường dài hơn, nên phải chạy nhanh để gặp lại khí dưới cánh ở mép sau.

**S04-02-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Nêu hiểu lầm phổ biến: hai luồng khí phải gặp lại nhau ở mép sau

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-MAT-CAT-CANH | 6,36,78,22 |  |  |  |
| ⭐ e3 | A-HIEU-LAM | 6,36,78,22 | draw @0.1 0.9s |  |  |
| e4 | chữ "hiểu lầm: / gặp nhau ở mép sau?" (label, 56px, #FFC907) | 7,12,76,10 | fade @0.3 0.3s |  |  |

*Ghi chú:* Hai hạt khí xuất phát ở mép trước, hai đường đứt vẽ dần tới mép sau và chụm lại có dấu hỏi — đúng lời giải thích sai 'gặp lại khí dưới cánh ở mép sau'.

### S04-03 — Thật ra hai luồng không hề gặp lại nhau. Khí trên cánh chạy nhanh hơn thế nhiều, và tới mép sau sớm hơn hẳn.

**S04-03-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Thực tế: hai luồng không gặp lại, khí trên tới mép sau trước

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-MAT-CAT-CANH | 6,36,78,22 |  |  |  |
| e3 | A-SAI-X | 66,43,14,12 | pop @0.08 0.4s |  |  |
| ⭐ e4 | A-THUC-TE | 6,36,78,22 | fade @0.5 0.3s |  |  |
| e5 | chữ "khí trên tới / mép sau trước" (label, 56px, #FFFFFF) | 7,64,76,10 | fade @0.4 0.3s |  |  |

🔊 pop nhẹ ← e3.enter

*Ghi chú:* Dấu X cam gạch chỗ chụm ở mép sau đúng 'không hề gặp lại'; hạt vàng đã tới mép sau khi hạt trắng mới nửa đường đúng 'tới mép sau sớm hơn hẳn'.

### S04-04 — Chênh lệch này thật ra rất nhỏ, chỉ khoảng bảy phần trăm áp suất không khí quanh ta.

**S04-04-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Chênh áp rất nhỏ: chỉ khoảng 7% áp suất không khí

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e2 | A-THANH-AP-SUAT | 30,20,30,45 | grow @0.08 0.6s |  |  |
| e3 | chữ "chỉ chênh 7%" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.45 0.3s |  |  |
| e4 | chữ "áp suất không khí" (label, 56px, #FFFFFF) | 7,67,76,5.5 | fade @0.45 0.3s |  |  |

*Ghi chú:* Cột áp suất không khí cao 100%, lát vàng mỏng 7% ở đỉnh có ngoặc chỉ vào, đúng 'bảy phần trăm'.

### S04-05 — Nhưng cánh rộng hơn năm trăm mét vuông, mỗi mét vuông được đẩy lên hơn bảy trăm ki lô gam.

**S04-05-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Nhưng cánh rất rộng: mỗi mét vuông được đẩy lên hơn 700 kg

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | chữ "cánh hơn 500 m²" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.08 0.3s |  |  |
| e2 | A-MAY-BAY-TREN | 8,19,76,34 | scale_in @0 0.5s |  |  |
| ⭐ e3 | A-O-TA | 31,54,26,11.7 | drop @0.4 0.4s |  |  |
| e4 | chữ "1 m² × 700 kg" (label, 64px, #FFFFFF) | 7,67,76,6 | fade @0.4 0.3s |  |  |

*Ghi chú:* Máy bay nhìn trên, cánh tô vàng; ô 1 m² với quả tạ và mũi tên đẩy lên rơi xuống đúng 'mỗi mét vuông được đẩy lên'.

### S04-06 — Cộng cả đôi cánh là gần bốn triệu niu tơn, vừa bằng sức nặng bốn trăm tấn.

**S04-06-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Phép tính: chênh áp nhỏ × diện tích lớn = gần 4 triệu N, vừa bằng sức nặng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | chữ "7% × 525 m²" (label, 80px, #FFC907) | 7,14,76,7 | fade @0.03 0.3s |  |  |
| e2 | chữ "= gần 4 triệu N" (label, 80px, #FFC907) | 7,23,76,7 | pop @0.3 0.4s |  |  |
| ⭐ e4 | A-CAN-BANG | 18,33,54,36 | scale_in @0.55 0.5s |  |  |

*Ghi chú:* Phép tính hiện từng dòng; rồi hình cân bằng lực (lên = xuống) hiện đúng 'vừa bằng sức nặng'. Nối lại bài toán ở S01-02.

### S04-07 — Bẻ dòng khí và chênh áp suất không phải hai lực, mà là hai cách nhìn cùng một lực nâng.

**S04-07-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Bẻ dòng khí và chênh áp suất là hai cách nhìn cùng một lực nâng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-PANEL-DONG | 6,54,38,15 | scale_in @0 0.4s |  |  |
| e3 | A-PANEL-AP | 46,54,38,15 | scale_in @0.2 0.4s |  |  |
| ⭐ e4 | A-HOP-NHAT | 14,20,62,33 | draw @0.65 0.7s |  |  |
| e5 | chữ "hai cách nhìn, một lực" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.5 0.3s |  |  |

*Ghi chú:* Hai ô nhỏ hiện lần lượt đúng 'bẻ dòng khí' và 'chênh áp suất'; hai đường từ hai ô chụm thành một mũi tên lực nâng đúng 'cùng một lực nâng'.

### S04-08 — *(im lặng)*

**S04-08-a** · span [0, 1] · vào: `cut` · camera: `zoom_in` · nền #0B3D91
*Mục đích:* Giữ hình hai cách nhìn một lực để ý kịp ngấm

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-PANEL-DONG | 6,54,38,15 |  |  |  |
| e3 | A-PANEL-AP | 46,54,38,15 |  |  |  |
| ⭐ e4 | A-HOP-NHAT | 14,20,62,33 |  | pulse |  |
| e5 | chữ "hai cách nhìn, một lực" (label, 64px, #FFC907) | 7,12,76,6 |  |  |  |

## S05 · Tốc độ và cánh tà

### S05-01 — Còn tốc độ? Quay lại bàn tay ngoài cửa xe.

**S05-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Chuyển sang tốc độ: quay lại ví dụ bàn tay ngoài cửa xe

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | A-DUONG-PHO | 0,0,100,100 |  | shimmer |  |
| e3 | chữ "Còn tốc độ?" (label, 72px, #FFC907) | 7,12,76,6.5 | fade @0 0.3s |  |  |
| ⭐ e2 | A-O-TO | 6,44,76,24 | slide_right @0.45 0.6s |  |  |

*Ghi chú:* Câu hỏi mở cảnh; ô tô chạy vào lại đúng 'Quay lại bàn tay ngoài cửa xe'.

### S05-02 — Xe chạy ba mươi ki lô mét mỗi giờ, tay chỉ hơi bị đẩy. Chạy chín mươi, nhanh gấp ba, lực đẩy mạnh gấp chín.

**S05-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Nhanh gấp ba thì lực đẩy gấp chín — so 30 và 90 km/h

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-NANG-30 | 8,22,34,44 | grow @0.03 0.5s |  |  |
| e4 | chữ "30 km/h" (label, 56px, #FFFFFF) | 8,67.5,34,5.5 | fade @0.03 0.3s |  |  |
| ⭐ e3 | A-NANG-90 | 46,22,34,44 | grow @0.5 0.7s |  |  |
| e5 | chữ "90 km/h" (label, 56px, #FFFFFF) | 46,67.5,34,5.5 | fade @0.5 0.3s |  |  |
| e1 | chữ "nhanh x3, nâng x9" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.55 0.3s |  |  |

*Ghi chú:* Cột trái mọc đúng 'ba mươi … hơi bị đẩy'; cột phải với mũi tên dài gấp 9 (9 phần) mọc đúng 'Chạy chín mươi'.

### S05-03 — Lực nâng tăng theo bình phương tốc độ. Vì thế máy bay phải chạy đà tới gần ba trăm ki lô mét mỗi giờ.

**S05-03-a** · span [0, 0.45] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Quy luật: lực nâng tăng theo bình phương tốc độ

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e2 | A-DO-THI | 10,22,70,40 | draw @0.05 0.8s |  |  |
| e3 | chữ "lực nâng theo tốc độ²" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |

*Ghi chú:* Đồ thị đường cong vàng vẽ dần, ba chấm 1-4-9 nối lại ví dụ 30/90 km/h.

**S05-03-b** · span [0.45, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Vì thế máy bay phải chạy đà tới gần 300 km/h

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | A-DUONG-BANG | 0,0,100,100 |  | shimmer |  |
| ⭐ e2 | A-MAY-BAY | 6,51,70,15.5 | slide_right @0 0.7s |  |  |
| e3 | A-DONG-HO | 56,13,26,14.6 | pop @0.3 0.4s |  |  |
| e4 | chữ "gần 300 km/h" (number, 64px, #FFC907) | 31,29,48,6 | pop @0.35 0.4s |  |  |

🔊 whoosh nhẹ ← e2.enter

*Ghi chú:* Máy bay lao trên đường băng, vạch đường băng trôi; đồng hồ gần cuối cung; số bật đúng 'ba trăm'.

### S05-04 — Lúc cất cánh còn chậm, phi công thả cánh tà ở mép sau cánh, cho cánh rộng và cong hơn để thêm lực nâng.

**S05-04-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Khi cất cánh còn chậm: thả cánh tà cho cánh rộng và cong hơn, thêm lực nâng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-MAT-CAT-CANH | 6,36,78,22 | scale_in @0 0.5s |  |  |
| ⭐ e3 | A-CANH-TA | 66,46,20,13 | slide_down @0.38 0.6s |  |  |
| e4 | chữ "cánh tà: rộng + cong hơn" (label, 56px, #FFC907) | 7,66,76,6 | fade @0.45 0.3s |  |  |
| e5 | A-LUC-NANG | 26,16,16,28 | grow @0.82 0.5s |  |  |

*Ghi chú:* Cánh tà trượt ra sau và chúc xuống ở mép sau đúng 'thả cánh tà'; mũi tên lực nâng mọc đúng 'thêm lực nâng'.

## S06 · Động cơ

### S06-01 — Còn bốn động cơ? Cộng lại, chúng đẩy chưa tới một phần ba sức nặng máy bay.

**S06-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Động cơ: cộng lại lực đẩy chưa tới 1/3 sức nặng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e2 | A-THANH-LUC | 18,22,54,42 | grow @0.28 0.6s |  |  |
| e3 | chữ "sức nặng" (label, 52px, #FFFFFF) | 10,65.5,34,5 | fade @0.3 0.3s |  |  |
| e4 | chữ "lực đẩy" (label, 52px, #FFFFFF) | 46,65.5,34,5 | fade @0.3 0.3s |  |  |
| e1 | chữ "lực đẩy chưa tới 1/3" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.3 0.3s |  |  |

*Ghi chú:* Hai thanh mọc lên đúng 'Cộng lại': thanh cam (lực đẩy 4 động cơ) chưa tới vạch 1/3 của thanh nâu (sức nặng).

### S06-02 — Tức là động cơ không thể nhấc máy bay lên. Chúng chỉ đẩy máy bay lao tới, còn việc nâng là của đôi cánh.

**S06-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Động cơ không nhấc được máy bay, chỉ đẩy nó lao tới; việc nâng là của cánh

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e2 | A-DONG-CO | 6,28,54,20 | scale_in @0 0.5s |  |  |
| e3 | A-LUC-DAY | 60,33,24,10.1 | slide_right @0.45 0.4s |  |  |
| e4 | A-KHI-NGAC-NHIEN | 46,50,34,19.1 | pop @0.2 0.4s |  |  |
| e5 | A-LUC-NANG | 22,12,12,17 | grow @0.7 0.5s |  |  |
| e1 | chữ "động cơ chỉ đẩy tới" (label, 56px, #FFC907) | 7,70,76,5.5 | fade @0.3 0.3s |  |  |

*Ghi chú:* Động cơ phụt khí ra sau; Khỉ ngạc nhiên đúng 'không thể nhấc máy bay lên' (lần phản ứng 2); mũi tên cam ngang về trước đúng 'chỉ đẩy máy bay lao tới'; mũi tên vàng mọc từ đoạn cánh phía trên động cơ đúng 'việc nâng là của đôi cánh'.

## S07 · Tóm lại

### S07-01 — Tóm lại, động cơ đẩy máy bay chạy nhanh, cánh bẻ dòng khí xuống, tạo lực nâng thắng sức nặng bốn trăm tấn.

**S07-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Tóm lại cả chuỗi: động cơ → tốc độ → cánh → lực nâng thắng sức nặng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e1 | A-BAU-TROI | 0,0,100,100 |  | shimmer |  |
| ⭐ e2 | A-BON-LUC | 8,20,70,34 | scale_in @0.03 0.6s |  |  |
| e3 | chữ "Tốc độ + cánh = bay!" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.3 0.3s |  |  |
| e4 | A-KHI-VUI | 44,54,38,21.4 | pop @0.78 0.4s | bob |  |

🔊 pop ← e4.enter

*Ghi chú:* Máy bay giữa trời với bốn lực, nâng dài hơn sức nặng; Khỉ reo đúng 'thắng sức nặng bốn trăm tấn' (lần phản ứng 3).

### S07-02 — Đăng ký kênh để Khỉ khám phá cùng bạn thêm nhiều hiện tượng khoa học nhé!

**S07-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0078E0
*Mục đích:* Cảm ơn người xem và mời đăng ký kênh

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e4 | A-KHI-LOGO | 17,13,50,28.1 | scale_in @0 0.4s |  |  |
| e3 | chữ "Cảm ơn bạn / đã xem!" (title, 96px, #FFC907) | 7,44,76,14.5 | fade @0.1 0.3s |  |  |
| ⭐ e1 | A-NUT-DANG-KY | 19,62,46,9 | pop @0.35 0.4s | pulse |  |
| e5 | chữ "Giọng đọc tạo bằng AI" (label, 30px, #FFFFFF) | 7,96,76,2.6 | fade @0.1 0.3s |  |  |

🔊 click ← e1.enter
