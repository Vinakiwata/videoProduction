# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-30T13:05:38+07:00 · **Chốt:** 2026-11-30T13:05:39+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:9b9f5ce5fc0d` |
| `02_design/storyboard.yaml` | `267fb8033001f7ee` |
| `01_script/script.yaml` | `87243fec5835333a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 82.400s, tiếng 82.389s, lệch 0.011s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 82.400s, timing 82.422s, lệch 0.022s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 82,4 s dựng trên giọng thật (vieneu-mac) qua tờ khung mỗi 4 s (/tmp/t_am.png, 1–81 s), đối chiếu timing.yaml. 24 khung, 1,0–6,4 s mỗi khung; điểm tách khung chỉnh theo lặng thật (S01-02 lưới máy bay đúng 'bằng năm trăm chiếc', S05-03 thuyền đúng 'Gấp chính miếng ấy', khối thép chìm đúng 'nên chìm'). Hình khớp câu đang đọc ở mọi mốc: 1 s 'đinh thép: chìm' đúng 'Thả một cây đinh thép'; 5 s 'hơn 200.000 tấn' đúng 'chở đầy hàng, nặng hơn hai trăm nghìn tấn'; 9 s lưới 500 máy bay; 13 s 'cuối video: khi nào chìm?'; 17 s tàu chiếm chỗ của nước; 21 s 'Ác-si-mét tìm ra'; 25 s tàu hạ dần; 29 s 'bằng nhau: tàu nổi'; 33 s '195.000 m³'; 37–41 s khối thép (tàu nổi bên trái, khối chìm); 45 s khoang không khí + 'trung bình: nhẹ hơn nước'; 49 s câu chốt + Khỉ thích lắm; 53 s 'tới vạch: dừng'; 57 s cửa sông; 61 s 'nước chiếm chỗ không khí'; 65 s tàu 16 khoang; 69 s viên giấy bạc; 73 s thuyền nổi; 77 s bình luận; 81 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: 'TÀU 200.000 TẤN SAO KHÔNG CHÌM?!' → 'đinh thép: chìm' → 'hơn 200.000 tấn' → '= 500 máy bay 400 tấn' → 'bí mật trong thân tàu' → 'cuối video: khi nào chìm?' → 'tàu chiếm chỗ của nước' → 'nước đẩy ngược lên' → cân 'Ác-si-mét tìm ra' → 'sâu hơn: đẩy mạnh hơn' → 'bằng nhau: tàu nổi' → '195.000 m³', '78 bể bơi Olympic' → 'thép đặc: cạnh 29 m' → 'phần lớn là không khí' → 'nổi nhờ chiếm đủ nhiều nước' → 'vạch tải trọng', 'tới vạch: dừng' → 'nước ngọt: chìm sâu hơn' → 'khi nào chìm?', 'nước chiếm chỗ không khí' → '16 khoang… thủng 5 khoang: chìm' → 'vo chặt: chìm', 'gấp thuyền: nổi' → 'chở được bao nhiêu xu?' → màn kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | manifest.voice_source = scratch: giọng thật VieNeu-TTS (Xuân Vĩnh +2,5 nửa cung) chủ dự án tạo từ bộ giọng mới (sau khi sửa câu mở), 28 câu × 3 lượt. Kiểm không cần nghe tai: đếm đỉnh âm tiết từng đoạn so với kịch bản 0,90–1,08 ở 18/19 đoạn; S03-03 0,76 nhưng cả 3 lượt dài 5,7–6,1 s, tốc độ 4,42 âm tiết/giây đúng 25 âm tiết (bộ đếm gộp 'hai mươi chín mét' đọc liền) — không sót câu, không lặp. Chỉ nghe vẫn hiểu mạch: mỗi câu có chủ thể, số đọc thành chữ, tên ngoại đọc theo cách khai (Ác si mét, ô lim pích, ti ta ních). |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (giọng thật): 0 s ảnh bìa ('TÀU 200.000 TẤN SAO KHÔNG CHÌM?!', tàu nổi, đinh chìm, Khỉ thắc mắc, logo, whoosh); 1 s cốc nước và lời bắt đầu ngay 'Thả một cây đinh thép xuống nước', đinh rơi chạm đáy + bubble khoảng 1,7 s; 3,2 s tàu hàng trượt vào biển, 'hơn 200.000 tấn' bật khoảng 4 s. Móc là nghịch lý ai cũng thấy; 9–14 s câu giữ hai bí mật tới sau. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản (câu mở đã sửa theo kiểm chứng của chủ dự án); mọi asset đã vẽ thử và ghép đúng ô bằng hình thật trước khi duyệt thiết kế; các mặt cắt dọc đặt trên cảnh biển để khung không trống nửa dưới. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật (scratch = bản xử lý từ bộ giọng của chủ dự án), tổng 82,4 s, tốc độ trung vị 4,42 âm tiết/giây (đã hiệu chỉnh vào hồ sơ kênh, chỉ sửa hai dòng tốc độ, giữ chú thích). Ước tính lại 83,0 s, design lint SẠCH (chữ 'bằng nhau: tàu nổi' vào sớm hơn 0,25). Timeline sẽ khoá theo đúng các file này. |
