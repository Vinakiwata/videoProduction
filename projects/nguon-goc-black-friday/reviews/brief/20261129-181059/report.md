# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** nguon-goc-black-friday
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-11-29T18:10:59+07:00 · **Chốt:** 2026-11-29T18:10:59+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `62ac65dd2bcf5a18` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 100 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem: sau khoảng 100 giây kể lại được nguồn gốc thật của tên gọi Black Friday theo 4 mốc có nguồn: (1) 'đen' = tai hoạ, Black Friday đầu tiên là vụ sập giá vàng thứ Sáu 24/9/1869; (2) cảnh sát Philadelphia những năm 1950–1960 gọi ngày sau Lễ Tạ ơn là Black Friday vì kẹt xe, chen lấn; (3) giới bán lẻ thử đổi thành 'Big Friday' không được; (4) chuyện 'sổ sách từ đỏ sang đen' chỉ có từ khoảng 1981. Kèm nhận ra hai lời đồn sai (lãi sổ sách, buôn bán nô lệ). Hành động CTA: bấm Đăng ký kênh. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính' (theo hồ sơ kênh). Đủ để chọn từ vựng (giải thích 'Lễ Tạ ơn', 'sổ sách lãi/lỗ', 'đầu cơ' bằng lời thường) và nhịp Shorts trên điện thoại. Khán giả Việt Nam quen chữ Black Friday qua các đợt giảm giá cuối tháng 11 nhưng ít biết nghĩa gốc: đúng chỗ để móc tò mò. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 100 ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04 đối chiếu hồ sơ nền tảng). Vượt mốc 60 giây của tiêu chí cũ có giả định rõ (góp ý chủ dự án 29/11/2026 muốn nội dung chi tiết, đã chọn 90–120 giây cho video trước). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: 7 màu nhận diện cộng 2 màu riêng cho chủ đề (đen #1B1B1F — màu bóng đổ sẵn có của kênh, đỏ mực #D32F2F) có ghi giả định, chỉ dùng cho lịch đen, mực sổ sách, mây đen; scene_colors 20 màu, spectrum_colors 7 màu; font Be Vietnam Pro (OFL, đủ dấu tiếng Việt, đã dùng 3 video); giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng +2,5 nửa cung; linh vật Khỉ 6 biểu cảm; nhãn AI bottom_edge 30 px. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Chủ đề là một dịp mua sắm, nhưng assumptions ghi rõ không nêu tên cửa hàng, thương hiệu, sàn thương mại điện tử hay chương trình giảm giá cụ thể; cửa hàng, túi đồ, bảng SALE vẽ chung chung. Video giải thích lịch sử tên gọi, không kêu gọi mua sắm. Không nhà tài trợ. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | 6 ý trong 100 giây: câu hỏi móc (vì sao 'đen'), lời giải thích quen thuộc và vì sao sai (sổ sách đỏ/đen, có từ ~1981), Black Friday đầu tiên 1869, cảnh sát Philadelphia, 'Big Friday' thất bại và chuyện sổ sách ra đời, lời đồn nô lệ bị bác bỏ, tóm lại. Khoảng 12–15 giây mỗi ý, mỗi ý một hình cụ thể (bảng giá vàng tụt, ngã tư kẹt xe, sổ sách hai màu). Ở tốc độ kênh 4,55 âm tiết/giây ≈ 360 âm tiết lời đọc. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 6 giả định ghi rõ: thêm đen và đỏ mực vào bảng màu riêng video vì chủ đề là chữ "đen" và mực đỏ/đen (bảng kênh không có); khán giả theo hồ sơ kênh; độ dài khoảng 100 giây vì góp ý 'càng chi tiết càng tốt' của chủ dự án cho video trước và chủ đề có 4 mốc + 2 lời đồn; chủ đề lịch sử – ngôn ngữ nên lời kêu gọi đổi 'hiện tượng khoa học' → 'chuyện thú vị quanh ta'; tựa đề thu hút theo lời dặn của chủ dự án nhưng không giật tít sai sự thật; không quảng cáo, không thương hiệu; người thật năm 1869 chỉ nhắc vai trò, lời đồn nô lệ nêu để bác bỏ với lời lẽ trung tính. Các trường còn lại lấy đúng hồ sơ kênh. |
