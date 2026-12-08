# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-08T17:13:21+07:00 · **Chốt:** 2026-12-08T17:13:35+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `1683cf4768855b11` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube (video ngang): cùng khung 1920×1080@30, 600 giây trong giới hạn; lề an toàn trên 54 · dưới 120 · trái 96 · phải 96 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube (video ngang) 2026-12-08 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | goal nêu kết quả đo được: 'giải thích lại được vì sao rét ẩm miền Bắc 12°C cảm thấy buốt hơn 5°C ở châu Âu' kèm 4 nguyên nhân cụ thể, 'áp dụng được cách mặc 3 lớp', rồi hành động bình luận + đăng ký. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính' — có trình độ (THCS/THPT, người lớn không chuyên) và bối cảnh xem; đủ để chọn từ vựng phổ thông, giải thích thuật ngữ. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel: youtube, format 1920×1080 @30fps, platforms [youtube], target_duration_s 600; hồ sơ platforms/youtube.yaml canvas 1920×1080, max_duration_s 43200; BRF-A04 pass. Lệch hồ sơ kênh (Shorts) được ghi ở assumptions[1] theo yêu cầu chuyên mục video dài của chủ dự án. |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand.colors 7 màu + scene_colors 20 màu; fonts Be Vietnam Pro (OFL, đủ dấu tiếng Việt); voice 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' — BRF-A03 xác nhận có thật; mascot 8 biểu cảm. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false; kịch bản duyệt không nhắc sản phẩm/thương hiệu nào, chỉ địa danh Hà Nội, châu Âu, Xi-bia (ghi ở assumptions[3]). |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Kịch bản duyệt khoảng 1.500 từ ~ 1.500 âm tiết tiếng Việt; ở 150–200 âm tiết/phút là 7,5–10 phút, khớp 600 s. 6 chương + mở/kết, mỗi ý 60–105 s, có thí nghiệm và ví dụ nên không quá tham. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | assumptions ghi: audience lấy theo kênh; khung ngang 1920×1080 + chỉ YouTube + hồ sơ platforms/youtube.yaml (lệch kênh Shorts, lý do chuyên mục video dài 08/12/2026); kịch bản đã được chủ dự án duyệt; không quảng cáo. target_duration 600 khác default 60 nằm trong giả định chuyên mục video dài. |
