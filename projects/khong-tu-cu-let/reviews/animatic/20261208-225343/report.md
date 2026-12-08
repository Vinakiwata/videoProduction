# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** khong-tu-cu-let
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-08T22:53:43+07:00 · **Chốt:** 2026-12-08T22:53:45+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:9f337a2679af` |
| `02_design/storyboard.yaml` | `324087c1607d831d` |
| `01_script/script.yaml` | `6eb7e7e750453b28` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 33.933s, tiếng 33.920s, lệch 0.013s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 33.933s, timing 33.964s, lệch 0.031s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 34,0 s dựng với giọng thật (scratch = 11 đoạn vieneu-mac), 13 khung. Hình khớp câu đang đọc: cận bàn tay + lông vũ cùng câu móc; 'thử ngay' cùng câu 2; tiểu não; tín hiệu nhẹ đi; người khác cù; rô bốt cù thì sao; chậm 0,2 giây; não lọc bớt; câu hỏi bình luận; tập sau; màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: lông vũ trên tay → tự cù không nhột → não đoán trước → tín hiệu nhỏ lại → người khác cù thì cười → rô bốt thử → chậm một chút thì nhột lại → não lọc bớt → tự thử → tập sau → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã có giọng thật: voice_source = scratch (11 đoạn vieneu-mac, 3 lượt mỗi câu). Câu móc 1,56 s; ngừng sau dấu câu 0,04–0,46 s; tỉ lệ âm tiết 0,80–1,09; S03-01 đọc nhanh (5,29 âm tiết/giây) được cân chậm lại 0,92. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là cận bàn tay với lông vũ đang quét, chữ móc 4 từ 80 px + nhãn loạt; lời 'Bạn không thể tự cù lét chính mình.' vào từ 0 s cùng whoosh; câu móc dài 1,56 s; đổi khung khoảng mỗi 1,3–1,9 s; câu 2 mời thử ngay. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 4 cảnh đúng kịch bản đã duyệt; asset vẽ thật và ghép đúng ô (design ĐẠT); áp dụng luật khung 0 và móc giữa bài từ số liệu 08/12. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 34,0 s; timeline thêm nhịp thở và đuôi 1 s sẽ về khoảng 40 s, trong khung 35–42 s. design lint SẠCH với tốc độ đọc thật. |
