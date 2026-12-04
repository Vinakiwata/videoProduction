# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** dap-xe-che-do-hoc
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-04T15:59:53+07:00 · **Chốt:** 2026-12-04T15:59:55+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:5c03e9e5cf3b` |
| `02_design/storyboard.yaml` | `513e2ba92a4a0710` |
| `01_script/script.yaml` | `2db70f5d247c67e5` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 49.000s, tiếng 48.981s, lệch 0.019s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 49.000s, timing 49.003s, lệch 0.003s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 49,0 s dựng trên giọng thật (nguồn lời: scratch = 13 đoạn vieneu-mac đã xử lý), đối chiếu timing.yaml. 15 khung, ngắn nhất S01-01-a, S03-01-a, S04-01-b 2,4 s, dài nhất S03-02-a 4,6 s. Hình khớp câu đang đọc: 0 s đạp xe + chữ móc; 2,4 s não bật công tắc ở 'Không phải mẹo truyền miệng'; 5,2 s tim và máu lên não; 9,4 s BDNF; 13,5 s kết nối mới; 17,2 s đồng hồ '20 phút đi bộ nhanh'; 19,6 s hai cột ở 'Sau đó các em tập trung tốt hơn'; 22,5 s hai thanh 20%; 27,2 s dòng thời gian 4 tiếng + Khỉ; 31,6 s công thức; 34,6 s bạn nhỏ học 'vẫn nói được' + Khỉ; 37,0 s sáng học/chiều đạp; 40,0 s 'mỗi người một khác'; 42,9 s '20 phút' + Khỉ; 46,1 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: 'đạp xe 20 phút: não bật chế độ học' → 'khoa học đo được' → máu lên não → BDNF phân bón → kết nối mới → ba thí nghiệm có số (20 phút, 20%, 4 tiếng) → 'đạp 20 phút rồi học' → 'vẫn nói được' → 'sáng học, chiều đạp' → 'mỗi người một khác' → 'mai thử không? 20 phút' → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Giọng thật đã có (vieneu-mac, Xuân Vĩnh +2,5 nửa cung, 3 lượt mỗi câu, 49,0 s, trung vị 4,55 âm tiết/giây, độ trải cao độ 0,81 nửa cung). Đếm đỉnh âm tiết từng đoạn so với kịch bản: 13/13 đoạn tỉ lệ 0,87–1,12 (S02-02 1,12 vì 'BDNF' đọc thành 4 âm tiết 'bê đê en ép'). Chỉ nghe vẫn hiểu mạch; số đọc thành chữ. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (giọng thật): không ảnh bìa tĩnh — khung 0 đã là bạn nhỏ đạp xe (bánh quay, cây và vạch đường trôi), bong bóng não sáng và chữ móc 72 px; lời 'Hai mươi phút đạp xe có thể giúp bạn học nhanh hơn.' vào từ 0 s cùng whoosh; 2,4 s cắt sang não bật công tắc đúng lời 'các nhà khoa học đã đo được điều này'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 5 cảnh đúng kịch bản đã duyệt (móc → trong não → ba thí nghiệm → công thức → kết); mọi asset đã vẽ thật và ghép đúng ô (design ĐẠT); bong bóng não đã dời để không đè chữ móc và đầu bạn nhỏ. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật (scratch_voice), tổng 49,0 s trong ±15% của 55 s; script estimate lại ở 4,55 âm tiết/giây (50,1 s), design lint SẠCH với thời lượng mới. Timeline sẽ thêm nhịp thở 0,4 s/0,8 s. |
