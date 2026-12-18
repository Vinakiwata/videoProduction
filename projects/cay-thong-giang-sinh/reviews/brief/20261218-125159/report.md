# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-18T12:51:59+07:00 · **Chốt:** 2026-12-18T12:52:06+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `74aebe8c559abd91` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 60 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả cụ thể: người xem kể lại được vì sao cây thông gắn với Giáng Sinh, nêu được ba mốc (Strasbourg 1539, Victoria 1848, thông xanh là biểu tượng sự sống) và phân biệt truyền thuyết Martin Luther với sử liệu. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | Khán giả ghi rõ: học sinh trung học và người lớn tò mò, xem trên điện thoại. Đủ để chọn từ vựng (giải thích 'kịch thời trung đại', 'hội nghề') và nhịp độ Shorts 60 giây. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts; format 1080x1920 fps 30 khớp channel.yaml và platforms/youtube_shorts.yaml (max 180 s); target_duration_s 60.0 ≤ 60 giây mặc định kênh (chủ dự án 10/12/2026). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | Font Be Vietnam Pro (có dấu tiếng Việt, theo bộ nhận diện kênh); giọng VieNeu-TTS v3 Turbo Xuân Vĩnh là giọng có thật (BRF-A03 pass); màu đồng bộ với channel.yaml. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false có trong brief; không nhắc sản phẩm hay thương hiệu; assumptions ghi 'Không có quảng cáo hay tài trợ'. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Một ý chính (cây thông vì sao gắn Giáng Sinh, kèm ba mốc lịch sử và phần truyền thuyết) trong 60 giây khớp khối lượng 20–40 giây cho mỗi ý. Mục tiêu không quá tham. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | Năm giả định đều ghi rõ và truy về yêu cầu chủ dự án hoặc hồ sơ kênh: chủ đề độc lập (18/12/2026), 60 giây (10/12/2026), không quảng cáo, không nêu hãng và không nhạc nền, truyền thuyết Boniface và Luther được nêu là truyền thuyết. Ràng buộc nhãn AI đã đổi theo quyết định 08/12/2026 và ghi trong constraints. |
