# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** dua-an-luoi
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-16T23:06:14+07:00 · **Chốt:** 2026-12-16T23:06:16+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `19086ca26c2fa2f6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 75 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu dạng kết quả: sau ~75 s người xem giải thích lại được vì sao dứa tươi làm rát lưỡi (enzim bromelain cắt sợi đạm của lớp nhầy bảo vệ lưỡi), thấy cùng cơ chế khi ướp thịt bò với dứa cho mềm, hiểu vì sao dứa hộp thì không (nấu nóng làm enzim mất hình dạng), biết nướng hoặc luộc dứa để ăn không rát, và theo dõi kênh. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | Khán giả: học sinh trung học và người lớn tò mò, xem trên điện thoại (hồ sơ kênh). |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | Khung 1080×1920 30 fps cho YouTube Shorts/TikTok/Reels; 75 s (trong khung 75–90 s chủ dự án cho phép 16/12/2026). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | Bộ nhận diện kênh đủ: 7 màu, Be Vietnam Pro, giọng Xuân Vĩnh +2,5 nửa cung, scene_colors (thêm đỏ ớt #E0362B/#A8231B, chủ dự án duyệt 15/12/2026), linh vật Khỉ, logo. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false — không nhắc sản phẩm hay thương hiệu (sữa nói chung, không nhãn hiệu). |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Một câu hỏi chính (vì sao dứa tươi rát, dứa hộp không) và MỘT cơ chế (kéo enzim cắt lưới sợi đạm) đi theo chuỗi nhân quả: lưỡi có áo mưa sợi đạm → dứa có kéo cắt sợi → áo thủng nên rát → thấy tận mắt ở thịt bò ướp dứa → nhiệt làm kéo hỏng nên dứa hộp vô hại → mẹo nướng → lưỡi tự lành. Làm lại theo nhận xét chủ dự án 16/12: bỏ các ý ngoài lề (kim tinh thể, sâu bọ, ướp thịt, dạ dày). |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | assumptions: khán giả theo kênh; 75 s; làm lại tập #4 theo nhận xét chủ dự án (một cơ chế, liên kết nhân quả, hình một mạch bằng kính lúp); mở đầu 4 bước; giọng tempo 1,04, không --lively, ngắt chuyển vấn đề 1,1 s. |
