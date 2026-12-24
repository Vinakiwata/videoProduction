# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** pin-sac-80
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-24T22:14:09+07:00 · **Chốt:** 2026-12-24T22:14:10+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:667b1e9836ee` |
| `02_design/storyboard.yaml` | `b82544c82bce9ecf` |
| `01_script/script.yaml` | `ab22f221d099f618` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 56.733s, tiếng 56.725s, lệch 0.008s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 56.733s, timing 56.755s, lệch 0.022s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dựng từ giọng thật (voice_full 56,8 s, trung vị 4,71 âm tiết/giây), gần mục tiêu 60 s; đoạn dài S03-01 (5,97 s) và S04-02 (6,38 s) đã chia hai khung. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Theo thứ tự khung: vạch pin dừng 80% → thỏ và ốc → bên trong pin → hạt lithium → còn nhiều chỗ → xe buýt chật → 2 chặng → chặng 1 → chặng 2 rót chậm → đầy khi dòng gần 0 → ép nhanh chai → giữ 80% qua đêm → gần sáng mới đầy → hao mòn → không phải lỗi → tập sau → kết; chỉ nhìn nhãn vẫn theo được mạch. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | Mục cho phép na: chưa có giọng thật; kiểm ở cổng voice. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có điện thoại sạc, vạch pin 80%, chữ 'cố tình chậm?', nhãn loạt, Khỉ thắc mắc; đổi hình ở 3,5 s và 7,7 s; gỡ hiểu lầm 'sạc hỏng' và lời hứa 'chỗ trống bên trong viên pin' trước giây 11. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn; khi vẽ cần làm hạt lithium dễ thương, dễ nhận ra ở cả mặt cắt và xe buýt. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng giờ là giọng thật (to-animatic); tổng 56,8 s, không còn chênh với ước lượng 57,8 s đáng kể. |
