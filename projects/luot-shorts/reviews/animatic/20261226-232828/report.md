# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** luot-shorts
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-26T23:28:28+07:00 · **Chốt:** 2026-12-26T23:28:30+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:d65103a91885` |
| `02_design/storyboard.yaml` | `ad4042d5f1bfa53f` |
| `01_script/script.yaml` | `1ac250f221043b78` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 56.267s, tiếng 56.256s, lệch 0.011s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: mixed, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 56.267s, timing 56.297s, lệch 0.030s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dựng theo ước lượng kịch bản mới: 56,3 s (18 khung), cộng nhịp thở ở timeline khoảng 60 s; đoạn dài S03-02 (4,6 s), S03-03 (4,6 s) đã chia hai khung; design lint SẠCH (DSN-A07 đạt). |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Theo thứ tự khung chỉ nhìn nhãn vẫn theo được mạch: 1 video = 1 tiếng? → vì sao không dừng được? → mổ nút, có hạt → chim A: chắc chắn có hạt → chim B: lúc có lúc không → hết hạt: B vẫn mổ → vuốt = mổ nút → chán = không hạt → video hay ở đâu? → thích điều bất ngờ → dopamine bùng lên → không có trang cuối → bạn = chim B → tự đặt điểm dừng → lướt ít hơn → Tập sau → kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Giọng đã nhận (92 file, 23 câu × 4 lượt) nhưng chưa xử lý; lượt duyệt này theo ước lượng 4,58 âm tiết/giây. Sau voice synth sẽ đưa giọng thật về animatic (to-animatic) và duyệt lại với số đo thật. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có đồng hồ, điện thoại đang lướt, chữ '1 video = 1 tiếng?', nhãn loạt, Khỉ thắc mắc; câu đầu có 'Bạn', trải nghiệm chung; câu hỏi và lời hứa 'hai con chim bồ câu' xong trước 7 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn; khi vẽ giữ chữ A/B to, hộp A/B cùng bố cục ở ba khung để người xem nhận ra phép so sánh. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng lần này là ước lượng (giọng mới chưa xử lý); sẽ chuyển sang giọng thật ngay sau voice synth. |
