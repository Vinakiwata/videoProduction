# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-11-29T20:13:02+07:00 · **Chốt:** 2026-11-29T20:13:03+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `d4d745f744853dbc` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 100 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem: sau khoảng 100 giây kể lại được tin FCC cho phép có điều kiện (25/11/2026) SpaceX phóng tới 1 triệu vệ tinh Starmind làm trung tâm dữ liệu AI; hiểu quy mô (gần 60 lần khoảng 17.000 vệ tinh hiện có), lý do đưa lên quỹ đạo (nắng gần liên tục, không cần nước làm mát, ~175 kW máy tính mỗi vệ tinh, nối bằng laser), thách thức (toả nhiệt trong chân không, va chạm/rác vũ trụ, phản đối, kế hoạch rác chưa duyệt) và mốc hạn (2033, 2040). Hành động CTA: bấm Theo dõi kênh. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính' (theo hồ sơ kênh). Đủ để chọn từ vựng: giải thích 'trung tâm dữ liệu', 'quỹ đạo', 'bức xạ nhiệt' bằng lời thường; số lớn so sánh trực quan (1 triệu vs 17.000). |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 100 ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04). Vượt mốc 60 giây của tiêu chí cũ có giả định rõ (chủ dự án muốn nội dung chi tiết). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: 7 màu nhận diện, scene_colors 20 màu, spectrum_colors 7 màu; font Be Vietnam Pro (OFL, đủ dấu tiếng Việt); giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng +2,5 nửa cung; linh vật Khỉ 6 biểu cảm và logo; nhãn AI bottom_edge 30 px. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Tên SpaceX, Amazon, Viasat xuất hiện vì là chủ thể của tin thời sự (giả định ghi rõ: không trả tiền, không quảng bá); tên lửa, vệ tinh vẽ chung chung, không logo hãng; không kêu gọi mua hay dùng dịch vụ. Không nhà tài trợ. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | 5 ý trong 100 giây: tin chính (FCC cho phép), quy mô (17.000 vs 1 triệu, độ cao, tên Starmind), vì sao lên trời (điện, nước, nắng liên tục, 175 kW, laser), thách thức (toả nhiệt, va chạm, phản đối, rác chưa duyệt), mốc hạn và kết luận. Khoảng 15–20 giây mỗi ý, mỗi ý một hình cụ thể; ở 4,55 âm tiết/giây ≈ 400 âm tiết. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 5 giả định ghi rõ: tin thời sự 4 ngày tuổi, số liệu theo bản tin và bài khoa học, nói rõ 'có điều kiện'; độ dài 100 giây theo góp ý chi tiết; ảnh bìa đặc biệt theo lời dặn (Trái Đất nhìn từ quỹ đạo, dòng sông vệ tinh, chữ 1 TRIỆU viền đậm, logo kênh; làm lại theo góp ý và bỏ chữ TIN NÓNG theo yêu cầu); kêu gọi Theo dõi theo lời dặn 'follow kênh' và mời bình luận; tên công ty là chủ thể tin, không quảng cáo, không logo, không cá nhân. Khán giả theo hồ sơ kênh. |
