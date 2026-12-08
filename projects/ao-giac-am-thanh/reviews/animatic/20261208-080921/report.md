# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ao-giac-am-thanh
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-08T08:09:21+07:00 · **Chốt:** 2026-12-08T08:09:22+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:4dfa754454ce` |
| `02_design/storyboard.yaml` | `974eda37b75f0c9f` |
| `01_script/script.yaml` | `e971bb8159e80b4b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 34.733s, tiếng 34.789s, lệch 0.056s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 34.733s, timing 34.789s, lệch 0.056s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 34,8 s dựng trên giọng thật (nguồn lời: scratch = 12 đoạn vieneu-mac đã xử lý; 3 đoạn im 1,6 s cho giọng nhiễu), đối chiếu timing.yaml. 17 khung. Hình khớp câu đang đọc: 0 s bạn nhỏ đeo tai nghe + chữ móc, khoảng 1,0 s cảnh gần; 2,1 s loa 'bật tiếng lên!', khoảng 3,7 s dấu hỏi + Khỉ ở 'bạn nghe ra chữ gì?'; 4,7 s lượt 1; 6,3 s thẻ 'Hôm nay trời đẹp quá'; 8,3 s lượt 2; 9,9 s hai dải y nguyên ở 'Rõ hơn hẳn'; 12,6 s thẻ 'Hôm nay tôi mệt quá'; 14,8 s lượt 3; 16,4 s bịt tai + Khỉ ngạc nhiên; 19,4 s 'câu thật:'; 20,6 s câu thật + dấu tích; 21,7 s sóng rõ → chỉ còn nhịp; 24,8 s não lấp chỗ trống; 28,6 s 'trời đẹp hay tôi mệt?' + Khỉ vui; 31,8 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: não bạn sẽ nghe ra câu không có thật → bật tiếng, nghe thử → đọc câu → nghe lại → âm y nguyên → đọc câu khác → nghe lại → não tự thêm → câu thật → âm chỉ còn nhịp → não lấp chỗ trống → bạn nghe câu nào? → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Giọng thật đã có (vieneu-mac, Xuân Vĩnh +2,5 nửa cung, 3 lượt mỗi câu, 34,8 s, trung vị 4,58 âm tiết/giây, độ trải cao độ 2,12 nửa cung). Đếm đỉnh âm tiết so với kịch bản: 0,90–1,0 ở 11/12 đoạn; S03-04 'Vì câu thật chỉ là:' 1,2 — soi đường bao 20 ms: đủ 5 âm tiết, chữ 'là' kéo dài 0,45 s trước dấu hai chấm bị đếm thành hai đỉnh, không thừa chữ. Mép đầu/cuối thấp hơn mức đoạn 29,9–67,5 dB. Câu nguồn S03-05 'Hôm nay trời đẹp quá.' dài 1,1 s, 5 âm tiết rõ. Chủ dự án nghe lại ở bản cuối. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s trên giọng thật: không ảnh bìa tĩnh — khung 0 đã là bạn nhỏ đeo tai nghe, gợn sóng âm, chữ móc 72 px; lời 'Não bạn sẽ nghe thấy một câu không hề có thật.' vào từ đầu cùng whoosh; đổi hình ở khoảng 1,0 / 2,1 / 3,7 / 4,7 s (cảnh gần, loa, dấu hỏi, lượt 1) — lượt nghe đầu bắt đầu trước giây 5. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 5 cảnh đúng kịch bản đã duyệt; giọng thật khớp ước tính (34,8 so với 35,9 s); design lint SẠCH với độ dài khung mới. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật (scratch). Tổng 34,8 s, timeline thêm nhịp thở 0,4 s / 0,8 s giữa cảnh và đuôi 1 s sẽ về khoảng 41 s, sát mục tiêu 40 s. Sẵn sàng khoá timeline sau cổng voice. |
