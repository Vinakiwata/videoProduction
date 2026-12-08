# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** thia-lanh-hon
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-08T12:30:53+07:00 · **Chốt:** 2026-12-08T12:30:55+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:58c626463510` |
| `02_design/storyboard.yaml` | `7b240be3476c140a` |
| `01_script/script.yaml` | `291312dc88ceed22` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 35.667s, tiếng 35.700s, lệch 0.033s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 35.667s, timing 35.700s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 35,7 s (nguồn lời: ước tính theo âm tiết, 4,71 âm tiết/giây) theo bảng khung (13 khung) và timing.yaml. Hình khớp câu đang đọc: 0 s móc bên bàn ăn; 1,7 s hai bàn tay 'thìa lạnh hơn?!'; 2,9 s Khỉ ngạc nhiên; 4,1 s hai nhiệt kế bằng nhau; 6,7–8,8 s da chỉ biết mất nhiệt; 11,4 s hơi ấm từ tay sang; 14,8 s sắt kéo hơi ấm; 18,9 s gỗ giữ hơi ấm; 22,8 s nắng gắt; 25,8 s câu hỏi bình luận; 29,9 s tập sau; 32,5 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: thìa và đũa → tay thấy thìa lạnh → hai nhiệt kế bằng nhau → hơi ấm rời tay → sắt kéo đi nhanh, tay lạnh → gỗ giữ ở yên → nắng gắt ngược lại → tự thử → tập sau → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng 11 đoạn sẽ gửi chủ dự án — điểm dừng 1). Chỉ nghe nhịp sau khi có giọng. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là bạn nhỏ bên bàn ăn có thìa và đũa, chữ móc + nhãn loạt hiện sẵn; lời 'Thìa sắt và đũa gỗ lạnh như nhau.' vào từ 0 s cùng whoosh; đổi khung ở 1,7 s, 2,9 s và 4,1 s; câu 2 leo thang đẩy mâu thuẫn với cảm giác của người xem. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 4 cảnh đúng kịch bản đã duyệt; asset vẽ thật và ghép đúng ô (design ĐẠT); Khỉ ngạc nhiên dời khỏi đôi đũa. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (35,7 s; timeline thêm nhịp thở sẽ về khoảng 40 s, đúng mục tiêu 40 s). Timeline chưa khoá: dựng lại sau khi có giọng thật. |
