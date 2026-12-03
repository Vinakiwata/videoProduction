# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** xoa-mot-ngay
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-03T12:33:10+07:00 · **Chốt:** 2026-12-03T12:33:12+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:d396ff4bb18b` |
| `02_design/storyboard.yaml` | `9dfbee3546300e4d` |
| `01_script/script.yaml` | `499a347e1a99714b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 115.800s, tiếng 115.800s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 115.800s, timing 115.800s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 115,8 s (nguồn lời: ước tính theo âm tiết, 4,47 âm tiết/giây) qua tờ khung mỗi 4 s (/tmp/atc.png, 1–113 s), đối chiếu timing.yaml. 29 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s 'Samoa, cuối năm 2011' phòng đêm; 5 s 'dậy đã thứ Bảy'; 9–13 s địa cầu 'Trái Đất tự quay một vòng mất hai mươi bốn giờ'; 17 s hai nơi 'Việt Nam đang giữa trưa'; 21 s vòng 24 lát '360 độ chia 24'; 25 s bản đồ 24 múi; 29 s Greenwich 1884; 33 s 'đông cộng, tây trừ'; 37 s hai đồng hồ 'Việt Nam múi cộng bảy'; 41 s Trung Quốc 'một giờ chung'; 45 s Ấn Độ/Nepal; 49–53 s địa cầu +12/−12; 57 s 'gặp nhau ... lệch nhau trọn hai mươi bốn giờ'; 61 s bến cảng 1522; 65–69 s đường đổi ngày; 73 s 'sang tây +1'; 77 s Samoa phía Mỹ; 81 s bến container Úc/NZ; 85 s tuần lệch 'mất hai ngày làm việc'; 89 s −11 → +13; 93–97 s đồng hồ chạy liền, lịch nhảy; 101 s 4/7 hai lần; 105 s 'múi giờ là quy ước'; 109 s bình luận; 113 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: ảnh bìa 'CÓ NƯỚC XÓA MẤT 1 NGÀY?' → 'Samoa, cuối năm 2011', 'dậy đã thứ Bảy', 'vì sao? hiểu múi giờ' → 'quay 1 vòng: 24 giờ', 'nơi trưa, nơi nửa đêm', '360° : 24 = 15°', '24 múi giờ, lệch 1 giờ' → 'mốc 0: Greenwich năm 1884', 'đông: cộng · tây: trừ', 'Việt Nam: +7' (5 giờ → 12 giờ), 'Trung Quốc: 1 giờ chung', 'Ấn Độ +5:30 Nepal +5:45' → '+12 và −12', 'gặp nhau: lệch 1 ngày', '1522 ... thứ Tư / thứ Năm', 'đường đổi ngày: gần 180°', 'sang tây: +1 ngày' → 'Samoa: phía Mỹ từ 1892', 'lệch gần 1 ngày', 'mất 2 ngày làm việc', '−11 → +13', 'giờ vẫn chạy liền', 'lịch nhảy 1 ngày', '1892: 4/7 hai lần' → 'múi giờ là quy ước', 'múi giờ lạ nào nữa?', màn kết. Người xem hiểu múi giờ trước, rồi Samoa là ví dụ chốt. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng mới 24 đoạn sẽ gửi chủ dự án — điểm dừng 1, thay bộ 25 đoạn cũ). Chỉ nghe kịch bản vẫn hiểu mạch: câu hỏi mở 'Vì sao?', số và ký hiệu đọc thành chữ (cộng bảy, năm tiếng rưỡi, năm tiếng bốn mươi lăm phút, một trăm tám mươi độ), tên Samoa, New Zealand, Greenwich, Nepal có cách đọc. Sẽ duyệt lại cổng này trên giọng thật trước timeline. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): 0 s ảnh bìa (chữ vẽ sẵn trong vùng an toàn, tờ lịch 30 bị gạch, Khỉ thắc mắc, logo) + whoosh; 1 s phòng ngủ đêm, câu đầu 'Cuối năm hai nghìn không trăm mười một, cả nước Samoa đi ngủ tối thứ Năm, rồi thức dậy đã là thứ Bảy' + whoosh; khoảng 3,3 s chuyển sang phòng sáng với 'dậy đã thứ Bảy'. Câu thứ hai nối thẳng vào lời hứa giải thích múi giờ. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản mới (múi giờ là trọng tâm, Samoa là móc và ví dụ chốt theo yêu cầu chủ dự án); mọi asset (cảnh, địa cầu, bản đồ, đồng hồ, sơ đồ, lớp phủ) đã vẽ thật và ghép đúng ô; sơ đồ xen cảnh đời thường. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (tổng 115,8 s trong ±15% của 120 s, 4,47 âm tiết/giây theo hồ sơ kênh, hiệu chỉnh từ giọng thật video trước). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint SẠCH. Timeline chưa khoá: sẽ dựng lại animatic trên giọng thật rồi duyệt lại trước khi khoá. |
