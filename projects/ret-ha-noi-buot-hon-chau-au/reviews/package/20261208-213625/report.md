# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-08T21:36:25+07:00 · **Chốt:** 2026-12-08T21:36:26+07:00

## Kết luận: ❌ KHÔNG ĐẠT — điểm chất lượng 93/100

13 mục: 11 đạt, 1 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## ❗ Phải sửa trước khi đi tiếp

### PKG-A05 · [Nghiêm trọng] Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master
- **Hiện trạng:** Ảnh bìa chưa đạt: không giống khung 0 của master (PSNR độ sáng 22.5 dB < 35).
- **Cách sửa:** Xem hiện trạng, sửa sản phẩm rồi duyệt lại.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:4b77c832b0ad` |
| `10_final/video.mp4` | `08733ae76e73ba27` |
| `01_script/script.yaml` | `b66d601e90a8e4e1` |
| `00_brief/brief.yaml` | `da9425add207d555` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 63/70, Mô tả YouTube 2097/5000, Chú thích TikTok 273/2200, Chú thích Reels 275/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ❌ Trượt | Ảnh bìa chưa đạt: không giống khung 0 của master (PSNR độ sáng 22.5 dB < 35). |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 7 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1920×1080 thu về 320×180: chữ móc 130 px '12°C buốt hơn / 5°C?' trên tấm nền xanh đậm vẫn đọc rõ; nền cầu sắt mưa phùn với người đi xe máy khớp mở đầu video (0 s). |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Rét Hà Nội 12°C buốt hơn châu Âu 5°C: thủ phạm không phải độ ẩm' (64 ký tự ≤ 70): khẳng định, không mở bằng 'Vì sao', có từ khoá 'rét Hà Nội', 'độ ẩm'; video chứng minh đúng (S02 độ ẩm chỉ đúng phần nhỏ, S03–S06 bốn thủ phạm). Chú thích TikTok/Reels cùng ý, emoji vừa phải. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | youtube.txt: câu móc → 8 chương có mốc giây khớp timeline (0:31 S02, 1:22 S03, 2:09 S04, 2:43 S05, 3:29 S06, 4:05 S07, 4:42 S08) → CTA giống video; 7 nguồn tự nối; ghi công font Be Vietnam Pro (OFL), tiếng động và hình tự tạo. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | metadata ai_disclosure: true; mô tả có 'Giọng đọc tạo bằng AI (VieNeu-TTS).'; nhãn 30 px trong màn kết video; UPLOAD.md nhắc bật khai báo nội dung tổng hợp/AI khi tải lên (Luật Trí tuệ nhân tạo 134/2025/QH15). |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ➖ Không áp dụng | paid_promotion: false, brief is_advertising false; video không nhắc nhãn hàng hay tài trợ. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | made_for_kids: false với lý do khán giả là học sinh trung học và người lớn, không nhắm trẻ dưới 13 tuổi (COPPA/YouTube); nội dung không dùng nhân vật/đồ chơi hướng trẻ nhỏ. |
