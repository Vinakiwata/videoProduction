# Storyboard — Cửa sổ máy bay có một lỗ thủng, và nó giúp bạn an toàn

> Sinh tự động từ `storyboard.yaml` bằng `python -m vp design view`. Ảnh phác thảo: `storyboard.png`, `frames/`.

- **Bảng màu:** #0078E0, #FFC907, #FFFFFF, #5E270E, #FD8305, #669F2D, #0B3D91
- **Font:** Be Vietnam Pro / Be Vietnam Pro
- **Phong cách:** Minh hoạ phẳng (flat), nét tròn, bóng đổ nhẹ. Cảnh thật màu tự nhiên — cửa sổ máy bay nhìn từ trong khoang (vách kem, khung xám bo tròn, trời xanh có mây, lỗ nhỏ ở mép dưới), bầu trời cao có máy bay, ngọn núi có cờ, bạn nhỏ ngồi cạnh cửa sổ; sơ đồ (mặt cắt thân máy bay, tờ A4 và quả tạ, đường bay lặp, ô cửa vuông nứt góc, ô cửa bo tròn và hai cột, mặt cắt ba lớp kính, khiên) dùng bảng màu Khỉ Khám Phá trên nền xanh đậm

## Thư viện asset

| Mã | Loại | Mô tả | Màu |
|---|---|---|---|
| A-ANH-BIA | scene | Tranh ảnh bìa toàn khung: cửa sổ máy bay cận cảnh từ trong khoang, kính lúp viền vàng soi lỗ nhỏ ở mép dưới tấm kính; dải trên có chữ vẽ trong hình bằng Be Vietnam Pro 800 trong vùng an toàn: 'CỬA SỔ MÁY BAY' trắng, 'BỊ THỦNG?' vàng | #F2D49B, #E3BC78, #B4B4BC, #8C8C94, #8AA6CF, #3FA7E0, #0A2A66, #FFFFFF, #6B4A2E, #FFC907, #0B3D91 |
| A-CUA-SO | scene | Cửa sổ máy bay nhìn từ ghế trong khoang: vách khoang màu kem, khung xám bo tròn, tấm che nắng kéo lên một chút, trời xanh và mây trôi ngoài kia, một lỗ nhỏ xíu màu xanh đậm ở mép dưới tấm kính (ô cửa cỡ vừa ở giữa khung) | #F2D49B, #E3BC78, #B4B4BC, #8C8C94, #8AA6CF, #3FA7E0, #0A2A66, #FFFFFF |
| A-CUA-SO-GAN | scene | Cửa sổ máy bay nhìn từ ghế trong khoang: vách khoang màu kem, khung xám bo tròn, tấm che nắng kéo lên một chút, trời xanh và mây trôi ngoài kia, một lỗ nhỏ xíu màu xanh đậm ở mép dưới tấm kính — cận cảnh, ô cửa to chiếm gần hết khung, lỗ rõ hơn | #F2D49B, #E3BC78, #B4B4BC, #8C8C94, #8AA6CF, #3FA7E0, #0A2A66, #FFFFFF |
| A-CUA-SO-SUONG | scene | Cửa sổ máy bay nhìn từ ghế trong khoang: vách khoang màu kem, khung xám bo tròn, tấm che nắng kéo lên một chút, trời xanh và mây trôi ngoài kia, một lỗ nhỏ xíu màu xanh đậm ở mép dưới tấm kính — cận cảnh; một lớp sương trắng mờ phủ tấm kính rồi tan dần, mây hiện ra rõ, lặp lại | #F2D49B, #E3BC78, #B4B4BC, #8C8C94, #8AA6CF, #3FA7E0, #0A2A66, #FFFFFF |
| A-BAU-TROI | scene | Bầu trời ở độ cao bay: trên xanh thẫm, dưới xanh nhạt; máy bay trắng nhỏ bay ngang để lại vệt khói; mây và mặt đất xanh có dòng sông xa tít bên dưới | #145A9E, #1F7FC4, #4A98D6, #8AA6CF, #7CC36A, #5AA84C, #FFFFFF |
| A-NUI | scene | Ngọn núi đá xám có tuyết trên đỉnh, lá cờ cam bay trên đỉnh, chân núi cỏ xanh và cây thông, trời xanh có mây | #3FA7E0, #8C8C94, #5E5E66, #FFFFFF, #5AA84C, #2F7A3A, #6B4A2E, #FF7A2F, #8A5A2B |
| A-HANH-KHACH | scene | Bạn nhỏ áo cam ngồi ghế xanh cạnh cửa sổ máy bay, tay chỉ vào lỗ nhỏ ở mép dưới tấm kính, mỉm cười; mây trôi ngoài cửa | #F2D49B, #E3BC78, #B4B4BC, #8C8C94, #8AA6CF, #3FA7E0, #0A2A66, #FFFFFF, #145A9E, #1F7FC4, #FF7A2F, #6B4A2E, #FFC907 |
| A-VONG-LO | diagram | Lớp phủ trùng toạ độ cảnh cận A-CUA-SO-GAN: vòng vàng dày khoanh đúng lỗ nhỏ ở mép dưới tấm kính, nhấp nháy | #FFC907 |
| A-THAN-MAY-BAY | diagram | Sơ đồ cao (viewBox 600×700): mặt cắt tròn thân máy bay viền trắng, sàn khoang; tám mũi tên cam lớn từ giữa đẩy ra (khí trong khoang), mũi tên trắng nhỏ bên ngoài đẩy vào (không khí loãng); hai nhóm nhấp nháy lệch nhịp | #FFFFFF, #FD8305 |
| A-TO-A4 | diagram | Sơ đồ cao (viewBox 600×700): tờ giấy A4 trắng có dòng kẻ xanh ở dưới; quả tạ xanh lớn phía trên ép xuống bằng ba mũi tên cam, quả tạ nhún lên xuống; con số là chữ thật đặt ngoài hình | #FFFFFF, #0078E0, #FD8305 |
| A-CHU-KY | diagram | Sơ đồ cao (viewBox 600×700): đường bay nét đứt trắng lên xuống lặp lại nhiều lần (cất cánh, bay, hạ cánh); chấm trắng chạy dọc đường bay; mặt cắt thân máy bay tròn cam phồng lên xẹp xuống | #FFFFFF, #FD8305 |
| A-CUA-VUONG | diagram | Sơ đồ cao (viewBox 600×700): ô cửa vuông góc nhọn (kính xanh, khung trắng); bốn vết nứt cam ngoằn ngoèo lan ra từ bốn góc, nhấp nháy; vòng vàng nhỏ khoanh mỗi góc — không có hình máy bay vỡ | #FFFFFF, #0078E0, #FD8305, #FFC907 |
| A-BO-TRON | diagram | Sơ đồ cao (viewBox 600×700): trên — ô cửa bo tròn kính xanh có dấu tích vàng; dưới — thanh ngang trắng do hai cột đỡ: cột trái nứt cam và mờ đi, cột phải có viền vàng vẫn giữ (dự phòng) | #FFFFFF, #0078E0, #FD8305, #FFC907 |
| A-BA-LOP | diagram | Sơ đồ cao (viewBox 600×700): mặt cắt cửa sổ nhìn ngang — ba tấm nhựa trong dựng đứng: lớp trong mỏng (trái, phía khoang), lớp giữa dày vừa có một lỗ nhỏ gần mép dưới, lớp ngoài dày nhất (phải); bên phải lớp ngoài là trời xanh có mây trôi | #FFFFFF, #0078E0 |
| A-SANG-TRONG | diagram | Lớp phủ trùng ô A-BA-LOP: viền vàng sáng ôm lớp trong, nhấp nháy | #FFC907 |
| A-SANG-NGOAI | diagram | Lớp phủ trùng ô A-BA-LOP: viền vàng sáng ôm lớp ngoài; ba mũi tên cam từ phía khoang ép vào lớp ngoài, đẩy tới lui | #FFC907, #FD8305 |
| A-SANG-GIUA | diagram | Lớp phủ trùng ô A-BA-LOP: viền vàng sáng ôm lớp giữa; vòng cam khoanh lỗ nhỏ, nhấp nháy | #FFC907, #FD8305 |
| A-DAU-HOI | diagram | Lớp phủ trùng ô A-BA-LOP: dấu hỏi cam rất lớn đè lên lớp giữa, nhấp nháy | #FD8305 |
| A-KHE-KHI | diagram | Lớp phủ trùng ô A-BA-LOP: khe không khí giữa lớp giữa và lớp ngoài tô vàng mờ, nhấp nháy; chấm trắng chạy từ khoang qua lỗ vào khe; hai cặp mũi tên trắng bằng nhau ép vào hai mặt lớp giữa | #FFC907, #FFFFFF |
| A-NUT-VO | diagram | Lớp phủ trùng ô A-BA-LOP: vết nứt cam ngoằn ngoèo trên lớp ngoài, nhấp nháy; mũi tên cam ép sang lớp giữa; viền vàng sáng ôm lớp giữa (gánh thay) | #FD8305, #FFC907 |
| A-KHIEN | diagram | Sơ đồ cao (viewBox 600×700): tấm khiên vàng lòng xanh có dấu tích trắng, nhún nhẹ; ba ngôi sao trắng lấp lánh quanh khiên | #FFC907, #0078E0, #FFFFFF |
| A-BINH-LUAN | icon | Bong bóng bình luận trắng lớn có ba chấm và trái tim cam nhỏ ở góc | #FFFFFF, #FD8305, #0B3D91 |
| A-NUT-THEO-DOI | ui | Nút bo tròn lớn màu vàng, chữ "THEO DÕI" màu tối đậm ở giữa, tự thiết kế — không dùng logo nền tảng nào | #FFC907, #5E270E |
| A-KHI-THAC-MAC | mascot | Khỉ chống cằm thắc mắc — ảnh bìa | #FFC907, #5E270E, #0078E0 |
| A-KHI-NGAC-NHIEN | mascot | Khỉ ôm má ngạc nhiên — hơn 300 kg đè lên mỗi ô cửa | #FFC907, #5E270E, #FD8305 |
| A-KHI-THICH-LAM | mascot | Khỉ giơ ngón cái — lớp giữa là khiên dự phòng | #FFC907, #5E270E, #FD8305 |
| A-KHI-VUI | mascot | Khỉ reo vui — mời bình luận | #FFC907, #5E270E, #FD8305 |
| A-KHI-LOGO | mascot | Logo tròn Khỉ Khám Phá — góc ảnh bìa và cảnh kết | #FFC907, #5E270E, #0078E0, #669F2D |

## S01 · Móc

### S01-00 — *(im lặng)*

**S01-00-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Ảnh bìa: cửa sổ máy bay bị thủng?

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-ANH-BIA | 0,0,100,100 |  |  |  |
| e9 | A-KHI-THAC-MAC | 64,50,20,11.25 |  |  |  |
| e10 | A-KHI-LOGO | 66,36,16,9 |  |  |  |

🔊 whoosh nhẹ ← e0.enter

*Ghi chú:* Ảnh bìa vẽ sẵn chữ trong vùng an toàn; tĩnh, đủ ngay khung 0.

### S01-01 — Lần tới ngồi cạnh cửa sổ máy bay, hãy nhìn sát mép dưới tấm kính. Bạn sẽ thấy một lỗ thủng nhỏ xíu.

**S01-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Nhìn sát mép dưới tấm kính: có một lỗ thủng nhỏ xíu

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-CUA-SO-GAN | 0,0,100,100 |  | shimmer |  |
| ⭐ e3 | A-VONG-LO | 0,0,100,100 | pop @0.7 0.4s |  |  |
| e2 | chữ "nhìn sát mép dưới: / một lỗ thủng nhỏ" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0.05 0.3s |  |  |

🔊 whoosh nhẹ ← e0.enter

*Ghi chú:* Vòng vàng bật đúng lúc lời nói 'một lỗ thủng nhỏ xíu'.

### S01-02 — Ở độ cao mười cây số, một lỗ thủng trên cửa sổ nghe thật đáng sợ. Nhưng chính nó đang giữ bạn an toàn, theo một cách khéo hơn bạn nghĩ.

**S01-02-a** · span [0, 0.5] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Lỗ thủng ở độ cao mười cây số nghe thật đáng sợ

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BAU-TROI | 0,0,100,100 |  | shimmer |  |
| e2 | chữ "cao 10 km / mà cửa sổ thủng?" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0.05 0.3s |  |  |

**S01-02-b** · span [0.5, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Nhưng chính lỗ đó giữ bạn an toàn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-CUA-SO-GAN | 0,0,100,100 |  | shimmer |  |
| ⭐ e3 | A-VONG-LO | 0,0,100,100 | pop @0.1 0.4s |  |  |
| e2 | chữ "nhưng nó giữ / bạn an toàn" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0.05 0.3s |  |  |

## S02 · Cửa sổ phải chịu gì

### S02-01 — Trước hết, hãy xem cửa sổ phải chịu gì. Ở độ cao bay, không khí ngoài kia loãng tới mức không thở nổi.

**S02-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Cửa sổ phải chịu gì: ngoài kia không khí loãng tới mức không thở nổi

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-BAU-TROI | 0,0,100,100 |  | shimmer |  |
| e2 | chữ "ngoài kia: không khí / loãng, không thở nổi" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0.3 0.3s |  |  |

### S02-02 — Nên máy bay bơm khí vào khoang, giữ cho bạn như đang đứng trên một ngọn núi cao khoảng hai nghìn bốn trăm mét.

**S02-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Khoang được bơm khí như đứng trên núi cao 2.400 m

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-NUI | 0,0,100,100 |  | shimmer |  |
| e2 | chữ "bơm khí vào khoang: / như đứng trên núi" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0.05 0.3s |  |  |
| e3 | chữ "2.400 m" (label, 56px, #FFC907) | 52,30,22,4.6 | pop @0.6 0.4s |  |  |

*Ghi chú:* Nhãn 2.400 m bật cạnh đỉnh núi đúng lúc lời đọc con số.

### S02-03 — Không khí trong khoang đẩy ra mạnh hơn hẳn bên ngoài đẩy vào. Mỗi ô bằng một tờ giấy A bốn bị đẩy ra với lực bằng sức nặng của hơn ba trăm ki lô gam.

**S02-03-a** · span [0, 0.38] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Trong khoang đẩy ra mạnh hơn ngoài đẩy vào

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "trong đẩy ra / mạnh hơn ngoài" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0.05 0.3s |  |  |
| ⭐ e2 | A-THAN-MAY-BAY | 7,22,76,49.88 | scale_in @0 0.5s |  |  |

**S02-03-b** · span [0.38, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Mỗi ô bằng tờ A4 bị đẩy với lực hơn 300 kg

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "mỗi ô cỡ tờ A4: / hơn 300 kg" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0.05 0.3s |  |  |
| ⭐ e2 | A-TO-A4 | 7,22,62,40.69 | scale_in @0 0.5s |  |  |
| e4 | A-KHI-NGAC-NHIEN | 58,58,26,14.63 | pop @0.7 0.4s |  |  |

🔊 pop ← e4.enter

*Ghi chú:* Khỉ ngạc nhiên (phản ứng 1) khi nghe 'hơn ba trăm ki lô gam'.

### S02-04 — Và lực ấy lặp lại sau mỗi lần cất cánh, hạ cánh.

**S02-04-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Lực ấy lặp lại sau mỗi chuyến bay

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "lặp lại mỗi chuyến bay" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| ⭐ e2 | A-CHU-KY | 7,22,76,49.88 | wipe @0 0.5s |  |  |

### S02-05 — Năm một nghìn chín trăm năm mươi tư, những chiếc Comet, máy bay phản lực chở khách đầu tiên, vỡ giữa trời vì vết nứt lan ra từ góc những ô cửa vuông.

**S02-05-a** · span [0, 0.57] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Năm 1954, máy bay phản lực chở khách đầu tiên Comet

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "1954: máy bay Comet" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.05 0.3s |  |  |
| ⭐ e2 | A-CUA-VUONG | 7,22,76,49.88 | scale_in @0 0.5s |  |  |

**S02-05-b** · span [0.57, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Vết nứt lan ra từ góc những ô cửa vuông

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e2 | A-CUA-VUONG | 7,22,76,49.88 |  |  |  |
| e3 | chữ "nứt từ góc / ô cửa vuông" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S02-06 — Từ đó, cửa sổ máy bay luôn bo tròn. Và mọi thứ phải được thiết kế để nếu một phần hỏng, vẫn còn dự phòng. Đó chính là chìa khóa của lỗ thủng.

**S02-06-a** · span [0, 0.3] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Từ đó cửa sổ luôn bo tròn

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "luôn bo tròn" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| ⭐ e2 | A-BO-TRON | 7,22,76,49.88 | scale_in @0 0.5s |  |  |

**S02-06-b** · span [0.3, 0.74] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Một phần hỏng thì vẫn còn dự phòng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e2 | A-BO-TRON | 7,22,76,49.88 |  |  |  |
| e3 | chữ "một phần hỏng: / vẫn còn dự phòng" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

**S02-06-c** · span [0.74, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Dự phòng là chìa khoá của lỗ thủng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-CUA-SO-GAN | 0,0,100,100 |  | shimmer |  |
| ⭐ e3 | A-VONG-LO | 0,0,100,100 | pop @0.1 0.4s |  |  |
| e2 | chữ "chìa khoá!" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |

## S03 · Ba lớp kính

### S03-01 — Cửa sổ máy bay thật ra có ba lớp nhựa trong.

**S03-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Cửa sổ có ba lớp nhựa trong

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "3 lớp nhựa trong" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| ⭐ e2 | A-BA-LOP | 7,22,76,49.88 | wipe @0 0.5s |  |  |
| e4 | chữ "khoang" (label, 48px, #FFFFFF) | 7,23.5,24,4.2 | fade @0.2 0.3s |  |  |
| e5 | chữ "ngoài trời" (label, 48px, #FFC907) | 53,23.5,30.5,4.2 | fade @0.2 0.3s |  |  |

### S03-02 — Lớp trong cùng, chỗ bạn chạm tay vào, chỉ để chống xước. Nó không chịu lực.

**S03-02-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Lớp trong chỉ chống xước, không chịu lực

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-BA-LOP | 7,22,76,49.88 |  |  |  |
| ⭐ e6 | A-SANG-TRONG | 7,22,76,49.88 | fade @0 0.4s |  |  |
| e3 | chữ "lớp trong: / chỉ chống xước" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| e4 | chữ "lớp / trong" (label, 48px, #FFFFFF) | 18.5,67.2,17,7 | fade @0.1 0.3s |  |  |

### S03-03 — Lớp ngoài cùng là lớp chính, gánh toàn bộ lực ép.

**S03-03-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Lớp ngoài là lớp chính, gánh toàn bộ lực ép

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-BA-LOP | 7,22,76,49.88 |  |  |  |
| ⭐ e6 | A-SANG-NGOAI | 7,22,76,49.88 | fade @0 0.4s |  |  |
| e3 | chữ "lớp ngoài: gánh lực" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| e4 | chữ "lớp / ngoài" (label, 48px, #FFFFFF) | 55.8,67.2,17,7 | fade @0.1 0.3s |  |  |

### S03-04 — Lớp giữa cũng đủ chắc để tự gánh lực ấy. Và lỗ thủng nằm chính trên lớp giữa này.

**S03-04-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Lớp giữa cũng đủ chắc, và lỗ nằm trên lớp giữa

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-BA-LOP | 7,22,76,49.88 |  |  |  |
| ⭐ e6 | A-SANG-GIUA | 7,22,76,49.88 | fade @0 0.4s |  |  |
| e3 | chữ "lớp giữa cũng chắc: / lỗ nằm ở đây" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| e4 | chữ "lớp / giữa" (label, 48px, #FFFFFF) | 38.3,67.2,17,7 | fade @0.1 0.3s |  |  |

### S03-05 — Vậy sao lại khoan thủng một lớp quan trọng như thế?

**S03-05-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Sao lại khoan thủng lớp quan trọng như thế?

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-BA-LOP | 7,22,76,49.88 |  |  |  |
| ⭐ e6 | A-DAU-HOI | 7,22,76,49.88 | fade @0 0.4s |  |  |
| e3 | chữ "sao lại khoan thủng?" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |

## S04 · Lỗ thủng làm gì

### S04-01 — Giữa lớp giữa và lớp ngoài có một khe không khí mỏng.

**S04-01-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Giữa lớp giữa và lớp ngoài có khe không khí mỏng

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-BA-LOP | 7,22,76,49.88 |  |  |  |
| ⭐ e6 | A-KHE-KHI | 7,22,76,49.88 | fade @0 0.4s |  |  |
| e3 | chữ "có khe không khí" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| e4 | chữ "khe" (label, 48px, #FFC907) | 51.3,67.2,12,7 | fade @0.2 0.3s |  |  |

### S04-02 — Lỗ thủng nối khe đó với khoang máy bay, nên áp suất hai bên lớp giữa luôn bằng nhau.

**S04-02-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Lỗ nối khe với khoang nên áp suất hai bên lớp giữa bằng nhau

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-BA-LOP | 7,22,76,49.88 |  |  |  |
| ⭐ e6 | A-KHE-KHI | 7,22,76,49.88 | fade @0 0.4s |  |  |
| e3 | chữ "lỗ nối khe với khoang: / hai bên bằng nhau" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S04-03 — Không bị đẩy bên nào, lớp giữa được nghỉ. Toàn bộ lực ép dồn hết lên lớp ngoài.

**S04-03-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Lớp giữa được nghỉ, lực dồn lên lớp ngoài

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-BA-LOP | 7,22,76,49.88 |  |  |  |
| ⭐ e6 | A-SANG-NGOAI | 7,22,76,49.88 | fade @0 0.4s |  |  |
| e3 | chữ "lớp giữa được nghỉ, / lực dồn lớp ngoài" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |

### S04-04 — Nhờ vậy, lớp giữa là một tấm khiên dự phòng còn nguyên sức, chờ sẵn.

**S04-04-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Lớp giữa là tấm khiên dự phòng còn nguyên sức

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "khiên dự phòng" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| ⭐ e2 | A-KHIEN | 7,22,62,40.69 | scale_in @0 0.5s |  |  |
| e4 | A-KHI-THICH-LAM | 58,58,26,14.63 | pop @0.45 0.4s |  |  |

🔊 pop ← e2.enter

*Ghi chú:* Khỉ thích lắm (phản ứng 2).

### S04-05 — Nếu lớp ngoài nứt, lớp giữa lập tức gánh thay, đủ để máy bay xuống thấp hơn và bay tiếp an toàn.

**S04-05-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Lớp ngoài nứt thì lớp giữa gánh thay, máy bay xuống thấp bay tiếp

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-BA-LOP | 7,22,76,49.88 |  |  |  |
| ⭐ e6 | A-NUT-VO | 7,22,76,49.88 | fade @0 0.4s |  |  |
| e3 | chữ "lớp ngoài nứt: / lớp giữa gánh thay" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| e4 | chữ "gánh / thay" (label, 48px, #FFC907) | 38.3,67.2,17,7 | fade @0.45 0.3s |  |  |

### S04-06 — Nói cách khác, lỗ thủng quyết định trước: nếu có lớp nào hỏng, đó phải là lớp ngoài.

**S04-06-a** · span [0, 1] · vào: `cut` · camera: `static` · nền #0B3D91
*Mục đích:* Lỗ quyết định trước: nếu hỏng, phải là lớp ngoài

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e2 | A-BA-LOP | 7,22,76,49.88 |  |  |  |
| ⭐ e6 | A-SANG-NGOAI | 7,22,76,49.88 | fade @0 0.4s |  |  |
| e3 | chữ "nếu hỏng: / lớp ngoài trước" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| e4 | chữ "an / toàn" (label, 48px, #FFC907) | 38.3,67.2,17,7 | fade @0.3 0.3s |  |  |
| e5 | chữ "hỏng / trước" (label, 48px, #FFFFFF) | 55.8,67.2,17,7 | fade @0.1 0.3s |  |  |

### S04-07 — Lỗ còn một việc nữa: cho hơi ẩm trong khe thoát ra, để kính đỡ đọng sương, bạn mới ngắm được mây.

**S04-07-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Lỗ còn cho hơi ẩm thoát, kính đỡ đọng sương

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-CUA-SO-SUONG | 0,0,100,100 |  | shimmer |  |
| e2 | chữ "cho hơi ẩm thoát: / kính đỡ mờ sương" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0.05 0.3s |  |  |

## S05 · Kết

### S05-01 — Vậy lỗ thủng nhỏ xíu ấy không phải lỗi. Người ta khoan nó có chủ đích, để mọi chuyện, kể cả khi hỏng, đều diễn ra theo đúng kế hoạch.

**S05-01-a** · span [0, 0.3] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Lỗ không phải lỗi

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-CUA-SO-GAN | 0,0,100,100 |  | shimmer |  |
| ⭐ e3 | A-VONG-LO | 0,0,100,100 | pop @0.15 0.4s |  |  |
| e2 | chữ "không phải lỗi!" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.05 0.3s |  |  |

**S05-01-b** · span [0.3, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Lỗ được khoan có chủ đích, để cả khi hỏng cũng theo kế hoạch

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e3 | chữ "khoan có chủ đích: / hỏng cũng theo kế hoạch" (label, 64px, #FFC907) | 7,12,76,10.5 | fade @0 0.3s |  |  |
| ⭐ e2 | A-KHIEN | 7,22,76,49.88 | scale_in @0 0.5s |  |  |

*Ghi chú:* Gọi lại tấm khiên dự phòng của S04-04.

### S05-02 — Lần tới bay, nhớ tìm nó nhé. Giờ bạn đã biết nó đang làm gì rồi.

**S05-02-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Lần tới bay, hãy tìm lỗ đó

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| ⭐ e0 | A-HANH-KHACH | 0,0,100,100 |  | shimmer |  |
| e2 | chữ "lần tới bay: tìm nó!" (label, 64px, #FFC907) | 7,12,76,6 | fade @0.05 0.3s |  |  |

### S05-03 — Bạn từng để ý chi tiết lạ nào khác trên máy bay? Bình luận cho Khỉ biết nhé!

**S05-03-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0B3D91
*Mục đích:* Bình luận chi tiết lạ khác trên máy bay

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e0 | A-CUA-SO | 0,0,100,100 |  | shimmer |  |
| e7 | chữ "chi tiết lạ nào khác?" (label, 64px, #FFC907) | 7,12,76,6 | fade @0 0.3s |  |  |
| e6 | A-BINH-LUAN | 9,22,44,13.92 | pop @0.3 0.4s | bob |  |
| ⭐ e8 | A-KHI-VUI | 58,58,26,14.63 | pop @0.5 0.4s |  |  |

🔊 pop ← e8.enter

*Ghi chú:* Khỉ vui (phản ứng 3).

### S05-04 — Theo dõi kênh để Khỉ khám phá cùng bạn thêm nhiều điều thú vị nhé!

**S05-04-a** · span [0, 1] · vào: `crossfade` · camera: `static` · nền #0078E0
*Mục đích:* Cảm ơn người xem và mời theo dõi kênh

| Phần tử | Nội dung | Hộp (x,y,w,h %) | Vào | Lặp | Ra |
|---|---|---|---|---|---|
| e4 | A-KHI-LOGO | 17,13,50,28.1 | scale_in @0 0.4s |  |  |
| e3 | chữ "Cảm ơn bạn / đã xem!" (title, 96px, #FFC907) | 7,44,76,14.5 | fade @0.1 0.3s |  |  |
| ⭐ e1 | A-NUT-THEO-DOI | 19,62,46,9 | pop @0.3 0.4s | pulse |  |
| e5 | chữ "Giọng đọc tạo bằng AI" (label, 30px, #FFFFFF) | 7,96,76,2.6 | fade @0.1 0.3s |  |  |

🔊 click ← e1.enter
