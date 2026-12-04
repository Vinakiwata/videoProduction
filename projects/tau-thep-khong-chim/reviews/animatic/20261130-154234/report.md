# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-30T15:42:34+07:00 · **Chốt:** 2026-11-30T15:42:36+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:cde06c6cd02e` |
| `02_design/storyboard.yaml` | `bba8703bb131a5cc` |
| `01_script/script.yaml` | `4900354431c91d50` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 116.000s, tiếng 115.989s, lệch 0.011s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 116.000s, timing 116.012s, lệch 0.012s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Bản làm sâu trên giọng thật: xem animatic 116,0 s (nguồn lời: scratch = giọng VieNeu từ bộ giọng của chủ dự án, 26 đoạn) qua tờ khung mỗi 4 s (/tmp/t_am.png, 1–113 s), đối chiếu timing.yaml. 30 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s 'đinh thép: chìm'; 5 s 'hơn 200.000 tấn'; 9 s lưới 500 máy bay đúng 'năm trăm chiếc máy bay'; 13 s 'bí mật bên trong thân tàu' + 'Titanic?'; 17 s 'đáy tàu sâu 16 m'; 21–25 s 'đáy bị đẩy lên mạnh hơn', '= lực đẩy'; 29 s cân Ác-si-mét; 33 s tàu chìm dần; 37 s khối nước; 41 s lưới bể; 45 s khối thép; 49 s khoang không khí; 53 s câu chốt; 57–61 s 'tàu quan tài'; 65 s vạch tải trọng; 69 s sức nổi dự trữ; 73 s khoang ngập; 77 s vách + khay đá; 81 s một khoang ngập; 85 s thuyền mành; 89 s 16 khoang; 93–97 s nước tràn qua vách; 101 s công ước; 105–109 s thuyền giấy bạc; 113 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: 'TÀU 200.000 TẤN SAO KHÔNG CHÌM?!' → 'đinh thép: chìm' → 'hơn 200.000 tấn', '= 500 máy bay 400 tấn' → 'bí mật bên trong thân tàu', 'Titanic?' → 'càng sâu, nước ép càng mạnh' → 'đáy tàu sâu 16 m', '16 tấn mỗi m²' → 'đáy bị đẩy lên mạnh hơn', '= lực đẩy' → cân 'Ác-si-mét tìm ra' → 'bằng nhau: tàu nổi' → '195.000 m³', '78 bể' → 'thép đặc: cạnh 29 m' → 'phần lớn là không khí' → 'nổi nhờ chiếm đủ nhiều nước' → '“tàu quan tài”' → 'vạch tải trọng' → 'sức nổi dự trữ' → 'khi nào chìm?' → 'vách kín nước = khay đá' → 'thủng 1 khoang: vẫn nổi' → 'gần 1.000 năm trước' → 'thủng 5 khoang' → 'nước tràn qua đỉnh vách' → 'công ước… 1914' → thuyền giấy bạc → màn kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | manifest.voice_source = scratch: giọng thật VieNeu-TTS (Xuân Vĩnh +2,5 nửa cung) chủ dự án tạo từ bộ giọng, 37 câu × 3 lượt. Kiểm không cần nghe tai: đếm đỉnh âm tiết từng đoạn so với kịch bản 0,90–1,11 (chênh lên chỉ ở đoạn có tên ngoại đọc 3 âm tiết) — không sót câu, không lặp. Chỉ nghe vẫn hiểu mạch: mỗi câu có chủ thể, số đọc thành chữ. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): 0 s ảnh bìa + whoosh; 1 s cốc nước, câu đầu bắt đầu ngay, đinh chạm đáy + bubble khoảng 1,7 s; 3,3 s tàu trượt vào biển, 'hơn 200.000 tấn' bật khoảng 4,8 s. Móc là nghịch lý ai cũng thấy; 9–14 s câu nối bí mật với số phận Titanic. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản làm sâu; mọi asset (kể cả 12 hình mới) đã vẽ thử và ghép đúng ô bằng hình thật; đã sửa khung trống nửa dưới ở phần thí nghiệm bằng cảnh bàn bếp, phóng to chậu/thuyền/đồng xu, sửa tàu nhỏ trên cuộn công ước bị chìm vào nền. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật (scratch), tổng 116,0 s, tốc độ trung vị 4,38 âm tiết/giây (đã hiệu chỉnh vào hồ sơ kênh, ước tính kịch bản 116,8 s). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint SẠCH sau khi ước tính lại. Timeline sẽ khoá theo đúng các file này. |
