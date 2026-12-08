# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ao-giac-am-thanh
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-08T08:00:12+07:00 · **Chốt:** 2026-12-08T08:00:14+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:498c477e1c64` |
| `02_design/storyboard.yaml` | `349e0b2332f4bbbe` |
| `01_script/script.yaml` | `9be16a25f605ef91` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 35.000s, tiếng 35.000s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 35.000s, timing 35.000s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 35,0 s (nguồn lời: ước tính theo âm tiết, 4,72 âm tiết/giây) qua tờ khung mỗi 2,5 s (/tmp/ag/atc.png), đối chiếu timing.yaml. 17 khung. Hình khớp câu đang đọc: 0 s bạn nhỏ đeo tai nghe + chữ móc, 1,1 s cảnh gần; 2,4 s loa 'bật tiếng lên!', 3,9 s dấu hỏi + Khỉ; 5,0 s lượt 1 (cột sóng, đoạn im); 6,6 s thẻ 'Hôm nay trời đẹp quá'; 8,3 s lượt 2; 9,9 s hai dải y nguyên; 12,3 s thẻ 'Hôm nay tôi mệt quá'; 14,5 s lượt 3; 16,1 s bịt tai + Khỉ ngạc nhiên; 19,3 s 'câu thật:'; 20,4 s câu thật + dấu tích; 21,5 s sóng rõ → chỉ còn nhịp; 24,9 s não lấp chỗ trống; 28,6 s 'trời đẹp hay tôi mệt?' + Khỉ vui; 31,8 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: não bạn sẽ nghe ra câu không có thật → bật tiếng, nghe thử → đọc câu → nghe lại → âm y nguyên → đọc câu khác → nghe lại → não tự thêm → câu thật → âm chỉ còn nhịp → não lấp chỗ trống → bạn nghe câu nào? → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng 12 đoạn sẽ gửi chủ dự án — điểm dừng 1). Ba đoạn im là chỗ phát giọng nhiễu, chỉ có ở bản mix (tạo từ đoạn S03-05 của giọng thật). Chỉ nghe kịch bản vẫn hiểu mạch; không thuật ngữ nước ngoài. Sẽ duyệt lại cổng này trên giọng thật. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): không ảnh bìa tĩnh — khung 0 đã là bạn nhỏ đeo tai nghe, gợn sóng âm chạy lên tai, chữ móc 72 px; lời 'Não bạn sẽ nghe thấy một câu không hề có thật.' vào từ 0 s cùng whoosh; đổi hình ở 1,1 / 2,4 / 3,9 / 5,0 s (cảnh gần, loa, dấu hỏi, lượt 1) đúng luật 10 giây đầu. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 5 cảnh đúng kịch bản đã duyệt; mọi asset đã vẽ thật và ghép đúng ô (design ĐẠT); thẻ câu thử nghiệm đã to lên 80 px và dấu hỏi dời khỏi mặt bạn nhỏ. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (tổng 35,0 s; timeline thêm nhịp thở sẽ về khoảng 41 s, sát mục tiêu 40 s). Điểm vào theo âm tiết đã khớp lời; design lint SẠCH. Timeline chưa khoá: sẽ dựng lại animatic trên giọng thật rồi duyệt lại. |
