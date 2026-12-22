# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** cu-khong-dao-mat
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-22T21:58:56+07:00 · **Chốt:** 2026-12-22T21:58:57+07:00

## Kết luận: ❌ KHÔNG ĐẠT — điểm chất lượng 89/100

12 mục: 11 đạt, 1 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## ❗ Phải sửa trước khi đi tiếp

### BRF-A01 · [Chặn] Brief đúng định dạng chuẩn
- **Hiện trạng:** 00_brief/brief.yaml sai schema 'brief' (1 lỗi):
- tại `assumptions/2`: {'Mở đầu theo luật giữ chân (claude/phan-tich-giu-chan-mo-dau.md)': "câu móc là điều ít người biết (mắt hình ống), không mở bằng 'cú quay đầu 270 độ'."} is not of type 'string'
- **Cách sửa:** Xem hiện trạng, sửa sản phẩm rồi duyệt lại.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `62a01507c3e7995a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ❌ Trượt | 00_brief/brief.yaml sai schema 'brief' (1 lỗi):<br>- tại `assumptions/2`: {'Mở đầu theo luật giữ chân (claude/phan-tich-giu-chan-mo-dau.md)': "câu móc là điều ít người biết (mắt hình ống), không mở bằng 'cú quay đầu 270 độ'."} is not of type 'string' |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 70 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả cụ thể: người xem giải thích lại được hai ý (vì sao cú không đảo mắt: mắt ống bị vòng xương giữ; vì sao quay đầu 270 độ không rách mạch: 14 đốt cổ và bốn đặc điểm mạch máu) và theo dõi kênh. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | Khán giả: học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính; giống các tập Động vật kỳ lạ đã đăng. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | Kênh khi-kham-pha, 1080×1920 30 fps theo channel.yaml và hồ sơ 3 nền tảng (BRF-A04 đạt); 70 s như tập #20, dưới giới hạn 180 s của Shorts. |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | Font Be Vietnam Pro, giọng VieNeu Xuân Vĩnh +2,5 nửa cung theo bộ nhận diện (BRF-A03 đạt). |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising false; không nhắc sản phẩm hay thương hiệu; giả định ghi rõ. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Hai ý chính (mắt ống, cổ xoay) trong 70 s, khoảng 30–35 s mỗi ý, vừa khối lượng. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | Bốn giả định truy về chủ dự án hoặc hồ sơ kênh: tập #21 đã hứa ở tập #20 và tập sau 'vì sao khỉ đít đỏ' (yêu cầu 22/12/2026), 70 s như loạt, mở đầu theo bản phân tích giữ chân, không quảng cáo và nhạc nền. Ràng buộc nhãn AI theo quyết định 08/12/2026. |
