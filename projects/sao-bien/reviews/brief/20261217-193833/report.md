# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** sao-bien
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-17T19:38:33+07:00 · **Chốt:** 2026-12-17T19:38:34+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `889d1d968e77b4a8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 70 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem: giải thích lại được 4 bước (chân ống kéo vỏ tới khi cơ vẹm mỏi, hé khe; lộn dạ dày qua miệng luồn vào khe; tiết dịch tiêu hoá biến thịt thành nước rồi hút; thu dạ dày về) và theo dõi kênh. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | Khán giả: học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính — đủ để chọn từ vựng phổ thông (vẹm, chân ống) và nhịp Shorts. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 30 fps, target 70 s; nền tảng Shorts/TikTok/Reels cùng khung dọc. Độ dài >60 s đã được chủ dự án cho phép (75–90 s, thử ~70 s) từ 16–17/12. |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | Brand chép từ kênh: 4 màu nhận diện + scene_colors, font Be Vietnam Pro (đủ dấu tiếng Việt), giọng VieNeu Xuân Vĩnh +2,5 nửa cung, linh vật Khỉ. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false — video không nhắc sản phẩm hay thương hiệu nào. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Một cơ chế (cách ăn bằng dạ dày lộn ngoài) chia 4 bước + một chi tiết chia sẻ, ~70 s ≈ 200 âm tiết/phút × 1,1 phút, vừa với 4–5 cảnh. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 4 giả định: khán giả lấy theo kênh; tập #17 đúng lời hứa cuối tập cá ngựa; độ dài ~70 s để so với hai tập thử trước; áp dụng bài học 17/12 (chữ khung 0, chi tiết chia sẻ, đổi cách dẫn hình, giới thiệu tập sau). Đều hợp lý với yêu cầu 'làm tiếp chủ đề mới'. |
