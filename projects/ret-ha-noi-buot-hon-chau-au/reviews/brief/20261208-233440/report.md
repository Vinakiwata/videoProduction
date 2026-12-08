# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-08T23:34:40+07:00 · **Chốt:** 2026-12-08T23:40:54+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `7e9f4f0a067343f9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube (video ngang): cùng khung 1920×1080@30, 290 giây trong giới hạn; lề an toàn trên 54 · dưới 120 · trái 96 · phải 96 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube (video ngang) 2026-12-08 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | goal: 'Sau khoảng 5 phút, người xem giải thích lại được vì sao rét ẩm miền Bắc 12°C cảm thấy buốt hơn 5°C ở châu Âu' + 4 nguyên nhân + mặc 3 lớp + bình luận/đăng ký — đo được. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính' — đủ để chọn từ vựng phổ thông. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | format 1920×1080 @30, platforms [youtube], target 290 s; platforms/youtube.yaml canvas 1920×1080; video thật 305 s. |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand colors + scene_colors, Be Vietnam Pro, giọng Xuân Vĩnh, mascot 8 biểu cảm; brand.ai_disclosure đã xoá theo quyết định chủ dự án (ghi ở assumptions). |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising false; không nhắc nhãn hàng. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Giọng thật 288,1 s cho 42 đoạn; timeline 305 s so mục tiêu 290 s (+5%); mỗi thủ phạm 30–50 s. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | assumptions ghi đủ: audience theo kênh; 16:9 + YouTube; kịch bản duyệt 08/12; 290 s do chủ dự án chọn; bỏ nhãn AI ở mọi nơi theo yêu cầu chủ dự án 08/12/2026, chủ dự án tự quyết khai báo khi tải lên. |
