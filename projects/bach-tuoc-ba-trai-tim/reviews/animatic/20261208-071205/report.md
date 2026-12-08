# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** bach-tuoc-ba-trai-tim
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-08T07:12:05+07:00 · **Chốt:** 2026-12-08T07:12:06+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:d3d724f72be4` |
| `02_design/storyboard.yaml` | `f93c93c88948485e` |
| `01_script/script.yaml` | `a8dc5574c4fab8c2` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 42.933s, tiếng 42.922s, lệch 0.011s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 42.933s, timing 42.959s, lệch 0.026s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 43,0 s dựng trên giọng thật (nguồn lời: scratch = 13 đoạn vieneu-mac đã xử lý), đối chiếu timing.yaml. 13 khung, ngắn nhất S04-01-a 1,3 s, dài nhất S04-03-a 4,7 s. Hình khớp câu đang đọc: 0 s bạch tuộc + ba tim + chữ móc; 2,3 s tim lớn hoá dấu hỏi ở 'Lạ hơn nữa'; 4,8 s hai tim mang; 8,1 s tim lớn bơm ra tám tay; 11,7 s tim người / ba tim; 15,7 s phun nước; 20,2 s nhịp tim phẳng + bò + Khỉ ngạc nhiên; 22,9 s giọt 'Cu'; 24,2 s hồng cầu 'Fe'; 27,2 s hai ống nghiệm + Khỉ đọc sách; 31,8 s biển sâu lạnh + nhiệt kế; 36,1 s 'bạn muốn mấy trái tim?' + Khỉ vui; 40,1 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: bạch tuộc có ba tim → một tim có dấu hỏi → hai tim cạnh mang → tim lớn bơm ra tay → người 4 ngăn / bạch tuộc 3 tim → phun nước bị ép → tim ngừng, bò dưới đáy → Cu xanh → Fe đỏ → có / thiếu ô xy → biển lạnh → hỏi mấy trái tim → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Giọng thật đã có (vieneu-mac, Xuân Vĩnh +2,5 nửa cung, 3 lượt mỗi câu, 43,0 s, trung vị 4,72 âm tiết/giây, độ trải cao độ 2,25 nửa cung). Đếm đỉnh âm tiết từng đoạn so với kịch bản: 0,91–1,06 (S04-03 0,91; S02-03 1,06), trong dải bình thường 0,86–1,07 — không sót hay lặp chữ. Mép đầu/cuối mỗi đoạn thấp hơn mức đoạn 27–64 dB (S03-01 mép đầu 27 dB là phụ âm 'Kh' bắt đầu sau 0,02 s, không phải tiếng click). Không tên nước ngoài cần phát âm. Chủ dự án nghe lại ở bản cuối. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s trên giọng thật: không ảnh bìa tĩnh — khung 0 đã là bạch tuộc đang bơi, ba tim đập, chữ móc 80 px hai dòng 'bạch tuộc: / 3 tim, máu xanh'; lời 'Bạch tuộc có ba trái tim, và máu màu xanh.' vào ở 0,06 s cùng whoosh; 2,3 s cắt sang tim lớn có dấu hỏi đúng câu 'một trái tim ngừng đập mỗi khi nó bơi'; 4,8 s sơ đồ hai tim mang bật ra cùng pop. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 5 cảnh đúng kịch bản đã duyệt; giọng thật khớp ước tính (43,0 so với 42,9 s); design lint SẠCH với độ dài khung mới. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật (scratch). Tổng 43,0 s, timeline thêm nhịp thở 0,4 s giữa câu / 0,8 s giữa cảnh và đuôi 1 s sẽ về khoảng 49 s, sát mục tiêu 48 s. Sẵn sàng khoá timeline sau cổng voice. |
