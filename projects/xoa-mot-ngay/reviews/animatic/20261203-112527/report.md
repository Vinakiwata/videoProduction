# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** xoa-mot-ngay
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-03T11:25:27+07:00 · **Chốt:** 2026-12-03T11:25:28+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:f1be3d217d4a` |
| `02_design/storyboard.yaml` | `99955fefa252fc04` |
| `01_script/script.yaml` | `ade7faea95517f42` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 100.400s, tiếng 100.400s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 100.400s, timing 100.400s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 100,4 s (nguồn lời: ước tính theo âm tiết, 4,47 âm tiết/giây) qua tờ khung mỗi 4 s (/tmp/x_am.png, 1–97 s), đối chiếu timing.yaml. 26 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s phòng ngủ đêm 'Hãy tưởng tượng bạn đi ngủ'; 5 s phòng sáng 'xóa luôn thứ Sáu'; 9 s bản đồ 'Samoa, cuối năm 2011'; 13 s đảo; 17 s tháp đồng hồ 'nửa đêm 29/12'; 21 s pháo hoa 'nhảy sang 31/12'; 25 s ba ô lịch; 29 s 'đường đổi ngày quốc tế'; 33 s '+1 ngày'; 37–41 s bến cảng 'Úc, New Zealand'; 45 s lịch tuần; 49 s đường mới; 53 s đồng hồ; 57 s cửa hàng 'vẫn được trả lương'; 61 s sinh nhật; 65 s Tokelau; 69 s tờ lịch cũ; 73 s bến cảng xưa 'năm 1892'; 77 s hai tờ 4/7; 81 s cán cân; 85 s Philippines; 89 s 'lịch là quy ước'; 93 s bình luận; 97 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: ảnh bìa 'CÓ NƯỚC XÓA MẤT 1 NGÀY?' → 'ngủ thứ Năm, dậy thứ Bảy', 'xóa luôn thứ Sáu', 'Samoa, cuối năm 2011' → 'Samoa: 186 nghìn dân', 'nửa đêm 29/12', 'nhảy sang 31/12', '29 · (trống) · 31' → 'đường đổi ngày quốc tế', 'sang phía tây: +1 ngày', 'Samoa ở phía Mỹ', 'lệch gần 1 ngày', 'mất 2 ngày làm việc mỗi tuần', 'tự chọn sang phía tây' → 'giờ vẫn liền, chỉ mất tên ngày', 'vẫn được trả lương', 'không có sinh nhật 30/12', 'Tokelau nhảy theo' → 'Samoa không mất trắng', 'năm 1892', '4/7 hai lần liền', '119 năm sau: trả lại', 'Philippines bỏ 31/12/1844' → 'lịch là quy ước', 'bạn xóa ngày nào?', 'Cảm ơn bạn đã xem!'. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng 25 đoạn sẽ gửi chủ dự án — điểm dừng 1). Chỉ nghe kịch bản vẫn hiểu mạch: câu hỏi 'Vì sao lại xóa một ngày?', số đọc thành chữ, tên Samoa, Tokelau, New Zealand, Philippines có cách đọc. Sẽ duyệt lại cổng này trên giọng thật trước timeline. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): 0 s ảnh bìa (chữ vẽ sẵn trong vùng an toàn, tờ lịch 30 bị gạch, Khỉ thắc mắc, logo) + whoosh; 1 s phòng ngủ đêm, câu đầu 'Hãy tưởng tượng bạn đi ngủ tối thứ Năm, rồi thức dậy đã là thứ Bảy' + whoosh; 4,6 s phòng sáng 'Không phải bạn ngủ quên' với tờ lịch bị gạch. Câu 'Chuyện này có thật' ở 8 s chốt cái móc. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản; mọi asset (9 cảnh, 20 bản đồ/sơ đồ/lớp phủ/icon) đã vẽ thử và ghép đúng ô bằng hình thật; chuỗi bản đồ đã được xen cảnh có hình đời thường. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (tổng 100,4 s, 4,47 âm tiết/giây theo hồ sơ kênh, hiệu chỉnh từ giọng thật video trước). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint SẠCH. Timeline chưa khoá: sẽ dựng lại animatic trên giọng thật rồi duyệt lại trước khi khoá. |
