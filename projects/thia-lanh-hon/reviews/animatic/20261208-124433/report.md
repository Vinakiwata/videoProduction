# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** thia-lanh-hon
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-08T12:44:33+07:00 · **Chốt:** 2026-12-08T12:44:35+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:02dcba7086e7` |
| `02_design/storyboard.yaml` | `7b240be3476c140a` |
| `01_script/script.yaml` | `480c2d3e574fafe0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 35.800s, tiếng 35.797s, lệch 0.003s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 35.800s, timing 35.831s, lệch 0.031s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 35,8 s dựng với giọng thật (scratch = 11 đoạn vieneu-mac), 13 khung. Hình khớp câu đang đọc: móc bên bàn ăn; hai bàn tay 'thìa lạnh hơn?!' cùng câu 2; hai nhiệt kế 'cùng nhiệt độ phòng'; da chỉ biết mất nhiệt; hơi ấm từ tay sang; sắt kéo hơi ấm; gỗ giữ hơi ấm; nắng gắt; câu hỏi bình luận; tập sau; màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: thìa và đũa → tay thấy thìa lạnh → hai nhiệt kế bằng nhau → hơi ấm rời tay → sắt kéo đi nhanh, tay lạnh → gỗ giữ ở yên → nắng gắt ngược lại → tự thử → tập sau → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã có giọng thật: voice_source = scratch (11 đoạn vieneu-mac, 3 lượt mỗi câu). Câu móc 1,62 s; ngừng sau dấu câu 0,0–0,48 s; tỉ lệ âm tiết 0,88–1,05; ba đoạn S03-02, S03-03, S04-01 được cân tốc độ nhẹ (tempo 1,02–1,05). |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là bạn nhỏ bên bàn ăn có thìa và đũa, chữ móc + nhãn loạt hiện sẵn; lời 'Thìa sắt và đũa gỗ lạnh như nhau.' vào từ 0 s cùng whoosh; câu móc dài 1,62 s; đổi khung khoảng mỗi 1,1–2,6 s; câu 2 leo thang đẩy mâu thuẫn với cảm giác của người xem. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 4 cảnh đúng kịch bản đã duyệt; asset vẽ thật và ghép đúng ô (design ĐẠT); Khỉ ngạc nhiên dời khỏi đôi đũa. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 35,8 s; timeline thêm nhịp thở và đuôi 1 s sẽ về khoảng 41 s, trong khung 35–45 s. design lint SẠCH với tốc độ đọc thật. |
