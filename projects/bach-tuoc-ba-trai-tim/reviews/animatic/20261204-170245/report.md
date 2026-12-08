# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** bach-tuoc-ba-trai-tim
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-04T17:02:45+07:00 · **Chốt:** 2026-12-04T17:02:47+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:f8e3e1d44422` |
| `02_design/storyboard.yaml` | `3e5ff2d72f25cc9c` |
| `01_script/script.yaml` | `d59570ab9d57247a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 44.267s, tiếng 44.266s, lệch 0.001s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 44.267s, timing 44.300s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 44,3 s (nguồn lời: ước tính theo âm tiết, 4,55 âm tiết/giây) qua tờ khung mỗi 3 s (/tmp/bt/atc.png), đối chiếu timing.yaml. 13 khung. Hình khớp câu đang đọc: 0 s bạch tuộc + 'bạch tuộc: 3 trái tim, máu màu xanh'; 2,2 s '1 tim ngừng khi bơi?'; 4,9 s hai tim mang + nhãn 'mang', 'tim mang'; 8,5 s tim lớn bơm khắp cơ thể; 12,5 s 'chia việc cho 3 tim' tim người/ba tim; 16,3 s phun nước, áp lực tăng; 20,5 s 'tim ngừng, nên thích bò' + Khỉ; 23,6 s giọt 'Cu'; 25,0 s hồng cầu 'Fe'; 28,1 s hai ống nghiệm + Khỉ; 33,0 s biển sâu lạnh; 37,2 s 'bạn muốn mấy trái tim?' + '3? 8? 100?' + Khỉ; 41,0 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: bạch tuộc có ba tim → một tim có dấu hỏi → hai tim cạnh mang → tim lớn bơm ra tay → người 4 ngăn / bạch tuộc 3 tim → phun nước bị ép → tim ngừng, bò dưới đáy → Cu màu xanh → Fe màu đỏ → ống có / thiếu ô xy → biển lạnh → hỏi mấy trái tim → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng 13 đoạn sẽ gửi chủ dự án — điểm dừng 1). Chỉ nghe kịch bản vẫn hiểu mạch: câu đầu là hai sự thật lạ, câu hai mở vòng tò mò được trả ở 20 s; không thuật ngữ nước ngoài; số đọc thành chữ. Sẽ duyệt lại cổng này trên giọng thật. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): không ảnh bìa tĩnh — khung 0 đã là bạch tuộc đang bơi (nhún, rong lắc, bong bóng), ba tim đập và chữ móc 72 px; lời 'Bạch tuộc có ba trái tim, và máu màu xanh.' vào từ 0 s cùng whoosh; 2,2 s tim lớn hoá trắng mờ có dấu hỏi đúng lời 'một trái tim ngừng đập mỗi khi nó bơi'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 5 cảnh đúng kịch bản đã duyệt (móc → ba tim chia việc → tim ngừng khi bơi → máu xanh → kết); mọi asset đã vẽ thật và ghép đúng ô (design ĐẠT); Khỉ vui đã dời khỏi bạch tuộc ở khung lời mời. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (tổng 44,3 s trong ±15% của 48 s; timeline thêm nhịp thở sẽ về gần 48–50 s). Điểm vào theo âm tiết đã khớp lời; design lint SẠCH. Timeline chưa khoá: sẽ dựng lại animatic trên giọng thật rồi duyệt lại. |
