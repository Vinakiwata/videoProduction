# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** xoa-mot-ngay
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-03T11:16:53+07:00 · **Chốt:** 2026-12-03T11:16:54+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `7647225fa0d0db78` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 110 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem: sau khoảng 110 giây kể lại được chuyện Samoa đi thẳng từ thứ Năm 29/12/2011 sang thứ Bảy 31/12/2011; giải thích được vì sao (đường đổi ngày không do hiệp ước cố định, Samoa ở phía Mỹ nên lệch gần trọn một ngày với Úc và New Zealand, mất hai ngày làm việc chung mỗi tuần); biết hệ quả (vẫn được trả lương, sinh nhật 30/12, Tokelau) và cú lật 1892 — rồi bình luận, bấm Theo dõi. Đo được: người xem nói lại được 'Samoa bỏ thứ Sáu 30/12/2011 để cùng ngày với Úc và New Zealand'. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience theo hồ sơ kênh: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính'. Đủ để chọn từ vựng: đường đổi ngày giải thích bằng bản đồ, không dùng 'múi giờ UTC' trong lời đọc. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 110 ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: 7 màu nhận diện, scene_colors 20 màu, font Be Vietnam Pro (OFL), giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng +2,5 nửa cung, linh vật Khỉ và logo, nhãn AI bottom_edge 30 px. CTA sửa về đúng câu các video trước. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Chủ đề lịch sử và địa lý (lịch, đường đổi ngày); không sản phẩm, thương hiệu hay nhà tài trợ. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Năm lớp trong khoảng 110 giây: móc (đi ngủ thứ Năm, thức dậy thứ Bảy) → chuyện gì xảy ra (nửa đêm 29/12/2011 ở Apia) → vì sao (đường đổi ngày, lệch gần một ngày, mất hai ngày làm việc, tự chọn sang phía tây) → hệ quả (giờ không mất, lương, sinh nhật, Tokelau) → cú lật (4/7/1892 hai lần, Philippines 1844) → kết + câu hỏi. Khoảng 15–25 giây mỗi lớp. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 9 giả định ghi rõ: khán giả theo kênh; độ dài 110 giây và mạch năm lớp; tiêu đề có emoji, ảnh bìa bỏ emoji; nghĩa của 'xóa một ngày' (giờ không mất); bỏ con số 775 người chỉ có một nguồn; thêm Philippines 1844; cách đọc tên riêng; cảnh có người vẽ dễ thương, không vẽ người thật; lời kêu gọi và câu hỏi bình luận. |
