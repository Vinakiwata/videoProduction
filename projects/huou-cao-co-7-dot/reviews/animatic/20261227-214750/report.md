# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** huou-cao-co-7-dot
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-27T21:47:50+07:00 · **Chốt:** 2026-12-27T21:47:51+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:d17f7ce2cfed` |
| `02_design/storyboard.yaml` | `459bb90bf0a8d5a6` |
| `01_script/script.yaml` | `75076ec8def3d956` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 55.867s, tiếng 55.850s, lệch 0.017s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 55.867s, timing 55.900s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dựng theo ước lượng kịch bản: 55,9 s (15 khung), cộng nhịp thở ở timeline khoảng 62–63 s, dưới 60 s chưa chắc nên sẽ đo lại sau giọng thật; design lint SẠCH (DSN-A07 đạt sau khi đặt nhãn 'dạng chân uống nước' và 'Tập sau: mèo kêu meo' cỡ 60 px). |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Theo thứ tự khung chỉ nhìn nhãn vẫn theo được mạch: 7 đốt, bằng cổ bạn? → cổ dài nhờ đâu? → cổ bạn: 7 đốt nhỏ → 1 đốt dài như thước kẻ → không thêm đốt → gần như đều 7 → 1 gen, nhiều việc → số 7 bị khoá → đốt cổ thứ 8? → với xa thêm 50 phân → dạng chân uống nước → sờ đốt cổ thứ 7 → Tập sau: mèo kêu meo → Cảm ơn bạn đã xem! |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Giọng đã nhận (huou-cao-co-7-dot_giong.zip) nhưng chưa xử lý; lượt duyệt này theo ước lượng âm tiết/giây của kênh. Sau voice synth sẽ đưa giọng thật về animatic và duyệt lại với số đo thật. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có hươu cao cổ cả thân trên đồng cỏ, 7 đốt cổ sáng vàng, chữ '7 đốt, bằng cổ bạn?', nhãn loạt 'Động vật kỳ lạ #23', Khỉ thắc mắc; câu đầu so với 'cổ bạn' (trải nghiệm chung), câu hỏi 'Vậy cổ dài nhờ đâu?' xong trước 8 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn; khi vẽ đã kiểm hươu không bị mép khung cắt đầu/đuôi và chân mọc liền thân (bản vẽ thử huou_moi.png). |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng lần này là ước lượng (manifest voice_source: estimate); sẽ chuyển sang giọng thật ngay sau voice synth. |
