# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** vi-sao-khong-nho-luc-be
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-30T21:50:09+07:00 · **Chốt:** 2026-11-30T21:50:12+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:66f131b5e9f4` |
| `02_design/storyboard.yaml` | `c2e08912a6e88a4f` |
| `01_script/script.yaml` | `ec4526961112f2f1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 96.000s, tiếng 96.055s, lệch 0.055s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 96.000s, timing 96.055s, lệch 0.055s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 96,1 s trên giọng thật (nguồn lời: scratch = giọng VieNeu từ bộ giọng của chủ dự án, 24 đoạn) qua tờ khung mỗi 4 s (/tmp/v_am.png, 1–93 s), đối chiếu timing.yaml. 25 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s 'hơn 1.000 ngày đầu đời'; 5 s khung ký ức trắng; 9 s não khoá + Khỉ ngạc nhiên; 13–17 s đồ chơi treo nôi, '1 tuần sau: vẫn nhớ'; 21 s phòng chụp não 'Science, 2025'; 25 s hồi hải mã + ảnh lạ; 29 s 'Memory, 2014'; 33–37 s biểu đồ 60/40; 41 s 'phai mạnh quanh 7 tuổi'; 45 s tế bào mới; 49 s chuột + mạch; 53 s thư viện; 57 s '2. chưa có lời'; 61 s bong bóng từ cũ; 65 s sách không tên; 69 s 'chuột: ký ức quay lại'; 73 s 6.641 người; 77 s ký ức ghép; 81–85 s 'rồi sao nữa?'; 89 s bình luận; 93 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: ảnh bìa 'VÌ SAO BẠN KHÔNG NHỚ LÚC LÀ EM BÉ?' → 'hơn 1.000 ngày đầu đời' → 'không nhớ gì trước 3 tuổi' → 'ký ức vẫn còn?' → 'thí nghiệm đồ chơi treo nôi', '1 tuần sau: vẫn nhớ' → 'Science, 2025: 26 em bé' → 'hồi hải mã sáng = nhớ lâu', 'từ 1 tuổi' → 'Memory, 2014: ghi lời kể lúc 3 tuổi' → '5–7 tuổi: hơn 60%', '8–9 tuổi: dưới 40%' → 'phai mạnh quanh 7 tuổi' → '1. não lớn quá nhanh' → 'Science, 2014: chuột', 'bớt tế bào mới: nhớ lâu hơn' → 'vừa viết, vừa xếp lại' → '2. chưa có lời' → 'không dùng từ mới để kể lại' → 'sách không tên: không tìm ra' → 'Science Advances, 2023', 'chuột: ký ức quay lại' → '6.641 người', 'gần 40%' → 'ký ức ghép từ ảnh, lời kể' → 'hỏi: “rồi sao nữa?”' → 'không quên vì lười, vì não lớn quá nhanh' → 'ký ức sớm nhất: mấy tuổi?' → màn kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | manifest.voice_source = scratch: giọng thật VieNeu-TTS (Xuân Vĩnh +2,5 nửa cung) chủ dự án tạo từ bộ giọng, 37 câu × 3 lượt. Kiểm không cần nghe tai: đếm đỉnh âm tiết từng đoạn so với kịch bản (0,77–1,09; đoạn thấp là đọc liền, thời lượng khớp đủ chữ) — không sót câu, không lặp. Chỉ nghe vẫn hiểu mạch: mỗi câu có chủ thể, số đọc thành chữ. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): 0 s ảnh bìa (chữ vẽ sẵn, em bé, khung ảnh mờ dần, Khỉ thắc mắc, logo) + whoosh; 1 s phòng em bé và câu đầu 'Hơn một nghìn ngày đầu đời…' bắt đầu ngay, lịch bóc bật + whoosh khoảng 1,2 s; 4 s chuyển sang dải khung ký ức trắng 'không nhớ gì trước 3 tuổi'. Móc là nghịch lý về chính người xem; 7,5–12 s gỡ hiểu lầm 'Sai rồi' và hứa 'ký ức vẫn còn'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản; mọi asset (6 cảnh có người, 20 sơ đồ) đã vẽ thử và ghép đúng ô bằng hình thật; các sơ đồ đã phóng to hết bề rộng vùng an toàn. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật (scratch), tổng 96,1 s, tốc độ trung vị 4,48 âm tiết/giây (đã hiệu chỉnh vào hồ sơ kênh, ước tính kịch bản 97,0 s). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint SẠCH sau khi ước tính lại. Timeline sẽ khoá theo đúng các file này. |
