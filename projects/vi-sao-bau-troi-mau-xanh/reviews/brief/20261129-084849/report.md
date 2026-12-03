# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** vi-sao-bau-troi-mau-xanh
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-11-29T08:48:49+07:00 · **Chốt:** 2026-11-29T08:48:50+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `e26343beb491ebb8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 55 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | goal dạng kết quả ở người xem: sau ~55 giây giải thích lại được 3 điều kiểm được — (1) bầu trời ban ngày xanh vì ánh nắng gồm nhiều màu và phân tử không khí tán xạ ánh xanh mạnh hơn hẳn ánh đỏ, (2) vì sao trời không tím, (3) vì sao hoàng hôn đỏ cam — kèm hành động CTA bấm Đăng ký kênh. Mỗi điều tương ứng một câu hỏi kiểm tra được sau khi xem. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính' — trình độ (trung học: đã biết ánh sáng trắng tách được thành 7 màu qua lăng kính, chương trình Vật lý), bối cảnh xem (điện thoại, Shorts dọc). Đủ để chọn từ ngữ: dùng 'tán xạ' kèm giải thích, tránh công thức λ⁻⁴. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | format 1080×1920 @ 30 fps, platforms youtube_shorts/tiktok/reels (cùng khung, BRF-A04 đạt), target_duration_s 55 ≤ 60 giây — đúng định dạng Shorts của kênh khi-kham-pha (channel: youtube_shorts). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh: 7 màu nhận diện + 20 màu cảnh tự nhiên (có #FF7A2F cam và các xanh trời #4A98D6/#8AA6CF dùng được cho trời ban ngày và hoàng hôn), font Be Vietnam Pro (thiết kế cho tiếng Việt, đủ dấu — dùng ở video trước), giọng VieNeu-TTS v3 Turbo Xuân Vĩnh (BRF-A03), linh vật Khỉ với các biểu cảm, logo, nhãn AI bottom_edge 30 px; bảng màu quang phổ 7 màu cầu vồng (brand.spectrum_colors, chủ dự án duyệt 29/11/2026) cho lăng kính, sóng và tia màu — cần cho chủ đề màu sắc ánh sáng. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false — chủ đề khoa học tự nhiên, không nhắc sản phẩm/thương hiệu/nhà tài trợ; ghi trong assumptions là mặc định kênh vì chủ dự án chỉ đưa chủ đề. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | 3 ý chính (ánh nắng nhiều màu → tán xạ ánh xanh → không tím + hoàng hôn đỏ) trong 55 giây ≈ 15–20 giây/ý cộng 1 giây ảnh bìa và ~6 giây lời kêu gọi; thấp hơn khung 20–40 giây/ý của skill nhưng hợp nhịp Shorts (video trước 4 ý trong 55 giây được chủ dự án duyệt). Ý 3 gộp 2 câu hỏi ngắn có chung cơ chế nên vừa thời lượng. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | assumptions ghi 4 giả định: khán giả theo hồ sơ kênh; mặc định kênh vì chủ dự án chỉ đưa chủ đề (Shorts 9:16, ~55 giây, 3 nền tảng, không quảng cáo) — hợp lý vì trùng video đã duyệt; phân bổ 3 ý ~15–20 giây/ý; chép bảng màu quang phổ của kênh. Không có quyết định nào chưa ghi. |
