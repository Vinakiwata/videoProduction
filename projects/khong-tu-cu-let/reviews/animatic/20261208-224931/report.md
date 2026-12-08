# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** khong-tu-cu-let
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-08T22:49:31+07:00 · **Chốt:** 2026-12-08T22:49:33+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:94183f13caa1` |
| `02_design/storyboard.yaml` | `324087c1607d831d` |
| `01_script/script.yaml` | `79cf5eb798f8195f` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 34.600s, tiếng 34.600s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 34.600s, timing 34.600s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 34,6 s (nguồn lời: ước tính theo âm tiết, 4,71 âm tiết/giây) theo bảng khung (13 khung) và timing.yaml. Hình khớp câu đang đọc: 0 s cận bàn tay + lông vũ 'không tự cù lét được!'; 1,7 s 'thử ngay'; 3,4 s bàn tay + Khỉ ngạc nhiên; 4,7–6,6 s tiểu não đoán trước; 8,4 s tín hiệu bị làm nhẹ; 12,5 s người khác cù; 15,5 s rô bốt cù thì sao?; 18,7 s chậm 0,2 giây; 22,1 s não lọc bớt; 26 s câu hỏi bình luận; 29 s tập sau; 31,4 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: lông vũ trên tay → tự cù không nhột → não đoán trước → tín hiệu nhỏ lại → người khác cù thì cười → rô bốt thử → chậm một chút thì nhột lại → não lọc bớt → tự thử → tập sau → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng 11 đoạn sẽ gửi chủ dự án — điểm dừng 1). Chỉ nghe nhịp sau khi có giọng. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là cận bàn tay với lông vũ đang quét, chữ móc 4 từ 80 px + nhãn loạt; lời 'Bạn không thể tự cù lét chính mình.' vào từ 0 s cùng whoosh; đổi khung ở 1,7 s, 3,4 s và 4,7 s; câu 2 mời thử ngay. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 4 cảnh đúng kịch bản đã duyệt; asset vẽ thật và ghép đúng ô (design ĐẠT); áp dụng luật khung 0 và móc giữa bài từ số liệu 08/12. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (34,6 s; timeline thêm nhịp thở sẽ về khoảng 40 s, trong khung 35–42 s). Timeline chưa khoá: dựng lại sau khi có giọng thật. |
