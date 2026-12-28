# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** ca-phe-tinh-reels
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-28T23:32:12+07:00 · **Chốt:** 2026-12-28T23:32:13+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:9e1ee13ead4d` |
| `10_final/video.mp4` | `cf9732f560cead94` |
| `01_script/script.yaml` | `45f93feacc718a16` |
| `00_brief/brief.yaml` | `9937c514168f8759` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 9 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, nguon_tham_khao.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = False, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 45/70, Mô tả YouTube 1382/5000, Chú thích TikTok 288/2200, Chú thích Reels 264/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn trong chữ đăng. |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.16 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube nêu tên mọi nguồn, không chèn link; nguon_tham_khao.txt đủ link (góp ý tối ưu 23/12/2026) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt nêu tên 6 nguồn, không link; nguon_tham_khao.txt đủ 7 link. |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg (khung 0, 1080×1920, 157 KB) thu về 108×192: chữ '2 calo' đọc được, ly cà phê phin có khói nhận ra ngay. Ảnh đúng nội dung (0–3,3 s). |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Cà phê gần như 0 calo mà vẫn làm bạn tỉnh hẳn' 46 ký tự, nêu vấn đề không nêu đáp án (theo luật 28/12/2026), từ khoá 'cà phê', 'tỉnh', trùng chữ bìa '2 calo' và câu mở S01-01; TikTok móc bằng nghịch lý chuối/cà phê rồi hỏi, không lộ đáp án; Reels gợi 'chặn một lời nhắn' (đúng S03-04); bản này đăng Reels trang Khỉ Khám Phá, video có câu cuối và logo Khỉ Khám Phá, phụ đề tiếng Anh đổi theo. Hashtag ≤ 5 mỗi nền tảng, YouTube có #shorts, #amthuc ghi vào hashtag.yaml. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | youtube.txt: câu móc nghịch lý, rồi ý chính đúng thứ tự video (buồn ngủ là lời nhắn, adenosine như chìa khoá, caffeine chìa giả chặn lời nhắn, tóm lại; cà phê + ngủ dưới 15 phút ghi rõ 'trong một nghiên cứu'; buồn ngủ quay lại; 5 tiếng còn một nửa; ly cuối trước 6 tiếng và hỏi bác sĩ nếu mất ngủ kéo dài), câu hỏi gốc 'Vì sao cà phê làm bạn tỉnh?' làm từ khoá, tập sau; một dòng nguồn (USDA FoodData Central gộp 2 bản ghi; link đủ 7 nguồn ở nguon_tham_khao.txt, PKG-A06 đạt). Đọc lại không thấy lỗi chính tả hay câu lặp. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Theo quyết định 08/12/2026 của chủ dự án: không đóng nhãn trong video; chủ dự án tự bật khai báo AI trên từng nền tảng. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ➖ Không áp dụng | brief.is_advertising = false; không nêu tên hãng cà phê hay sản phẩm nào trong video và chữ đăng. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | made_for_kids = false theo khán giả brief (học sinh trung học và người lớn), có lý do trong metadata.yaml. |
