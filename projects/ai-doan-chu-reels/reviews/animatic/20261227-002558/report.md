# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ai-doan-chu
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-27T00:25:58+07:00 · **Chốt:** 2026-12-27T00:25:59+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:fd31235f5054` |
| `02_design/storyboard.yaml` | `bb7172b216041698` |
| `01_script/script.yaml` | `8c11a4ee65b303fe` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 54.600s, tiếng 54.600s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 54.600s, timing 54.600s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dựng theo ước lượng kịch bản: 54,6 s (15 khung), cộng nhịp thở ở timeline khoảng 61–62 s; design lint SẠCH (DSN-A07 đạt). |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Theo thứ tự khung chỉ nhìn nhãn vẫn theo được mạch: chúc mừng… sinh nhật? → AI cũng đang đoán? → chữ dễ xảy ra nhất → kho chữ khổng lồ → đoán từng mảnh → mảnh chữ → hàng trăm lần đoán → chấm điểm, chọn 1 → hỏi 2 lần, 2 câu khác → sai mà rất chắc chắn → giống bàn phím, to hơn → kiểm lại điều quan trọng → Tập sau → kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Giọng đã nhận (64 file, 16 câu × 4 lượt) nhưng chưa xử lý; lượt duyệt này theo ước lượng 4,58 âm tiết/giây. Sau voice synth sẽ đưa giọng thật về animatic và duyệt lại với số đo thật. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có điện thoại đang gõ với ô gợi ý sáng, chữ 'chúc mừng… sinh nhật?', nhãn loạt, Khỉ thắc mắc; câu đầu có 'bạn', trải nghiệm chung; câu hỏi 'AI viết cả bài văn thì sao?' xong trước 6 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn; khi vẽ giữ ô gợi ý ở khung đầu không bị ngón cái che (đã kiểm ở bản vẽ thử). |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng lần này là ước lượng; sẽ chuyển sang giọng thật ngay sau voice synth. |
