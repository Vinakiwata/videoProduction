# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** sua-bat-tu
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-10T11:11:02+07:00 · **Chốt:** 2026-12-10T11:11:03+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:ad405bc20200` |
| `02_design/storyboard.yaml` | `3e4c7a4972d1dbce` |
| `01_script/script.yaml` | `fd2a9bef9d64a89a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 94.933s, tiếng 94.974s, lệch 0.041s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 94.933s, timing 94.974s, lệch 0.041s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 95,0 s dựng với giọng thật (scratch = 30 đoạn vieneu-mac), 30 khung; đối chiếu bản ghép hình thật /tmp/sb/ghep.png với lời từng câu: sứa lớn cùng câu móc; sơ đồ quay ngược cùng câu 2; bể sứa cùng 'sứa bất tử'; bàn tay cùng 'nhỏ hơn móng tay út'; vòng đời cùng 'một chiều'; sứa chìm cùng 'co lại'; polyp cùng 'một ngày rưỡi'; lọ cùng 'chỉ toàn polyp mới'; gen cùng '2022'; cá cùng 'bị cá ăn'; tàu cùng 'nước dằn'; màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: sứa → sứa quay ngược thành polyp → nhỏ cỡ móng tay → ăn phù du → vòng đời thường rồi chết → sứa này khác → co tròn, thành polyp, nảy sứa mới, vòng lặp → tế bào đổi → ai tìm ra? → phòng thí nghiệm, lọ đầy polyp → gen gấp đôi → nhà khoa học → nhưng cá vẫn ăn được → đi nhờ tàu khắp nơi → mời bình luận → tập sau gấu túi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã có giọng thật: voice_source = scratch (30 đoạn, 31 câu vieneu-mac, 3 lượt mỗi câu). Câu móc 1,94 s; tỉ lệ âm tiết đếm/kịch bản 0,78–1,19; tốc độ trung vị 4,63 âm tiết/giây, không chỉnh tempo toàn bài. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là con sứa trong suốt lớn, chữ móc 4 từ 80 px + nhãn loạt 'Động vật kỳ lạ #3'; lời 'Có loài sứa không bao giờ chết vì già.' vào từ 0 s cùng whoosh; câu 2 ở 2,0 s với sơ đồ quay ngược; đổi hình tiếp ở 4,9 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản đã duyệt; asset vẽ thật và ghép đúng ô (design ĐẠT); ba câu hỏi móc cách đều; không quá 2 sơ đồ liền nhau; lời kêu gọi gắn tập sau. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 95,0 s; timeline nhịp thở tự nhiên 0,3/0,6 s + đuôi 1 s về khoảng 106 s, trong khung 90–120 s chủ dự án chọn. design lint SẠCH với giọng thật. |
