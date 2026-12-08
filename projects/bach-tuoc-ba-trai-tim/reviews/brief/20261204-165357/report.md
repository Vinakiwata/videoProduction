# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** bach-tuoc-ba-trai-tim
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-04T16:53:57+07:00 · **Chốt:** 2026-12-04T16:53:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `c0fe847b84e940ee` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 48 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem: sau khoảng 48 giây giải thích lại được vì sao bạch tuộc có ba trái tim (hai tim mang bơm máu qua mang, tim lớn bơm máu giàu ô xy đi khắp cơ thể), vì sao tim lớn ngừng đập một lúc khi bơi nên nó thích bò, và vì sao máu màu xanh (chất chứa đồng thay sắt, xanh khi gặp ô xy, gần như không màu khi thiếu, hợp biển lạnh) — rồi bình luận một con số và bấm Theo dõi. Đo được: người xem nhắc lại được vai trò ba tim và lý do máu xanh. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience theo hồ sơ kênh: 'Học sinh trung học và người lớn tò mò'. Chủ đề sinh học lớp 7–11 (hệ tuần hoàn, động vật thân mềm). Từ vựng: không đọc 'hemocyanin', 'branchial', 'systemic' mà nói 'tim mang', 'tim lớn', 'chất chứa đồng'; so với hồng cầu chứa sắt quen thuộc. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 48 ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: màu nhận diện, scene_colors, font Be Vietnam Pro (OFL), giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng +2,5 nửa cung, linh vật Khỉ và logo, nhãn AI bottom_edge 30 px; CTA đúng câu của kênh. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Chủ đề động vật học; không sản phẩm, thương hiệu, thuỷ cung hay nhà tài trợ; bạch tuộc vẽ hoạt hình, không ảnh thật. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Mục tiêu 48 giây (rút từ 55 s sau khi đếm âm tiết; số liệu kênh cho thấy độ dài không quyết định tỉ lệ ở lại xem, ngắn hơn giúp xem hết) cho một mạch: móc + vòng tò mò (khoảng 6 s) → ba trái tim chia việc (khoảng 12 s) → tim lớn ngừng khi bơi, thích bò (khoảng 9 s) → máu xanh nhờ đồng, không màu khi thiếu ô xy (khoảng 11 s) → hợp biển lạnh (khoảng 4 s) → kêu gọi bình luận một con số + theo dõi (khoảng 7 s). Vừa với 2 ý chính có chung một mạch nhân quả. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 7 giả định ghi rõ: khán giả theo kênh; mục tiêu tăng xem và tương tác + luật móc 2 giây (câu đầu 10 âm tiết, câu hai mở vòng tò mò, khung 0 động kiêm ảnh bìa); mạch 48 s; không đọc tên khoa học; nguồn và mức độ cho 'tim ngừng khi bơi' (nói 'một lúc'); bỏ con số 'kém bốn lần' vì chỉ có ở trang phổ thông; bạch tuộc hoạt hình, Khỉ 3 lần. |
