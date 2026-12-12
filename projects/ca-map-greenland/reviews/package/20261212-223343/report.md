# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** ca-map-greenland
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-12T22:33:43+07:00 · **Chốt:** 2026-12-12T22:33:45+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:699c020900f3` |
| `10_final/video.mp4` | `36a0b66098a5ff11` |
| `01_script/script.yaml` | `f3d13f47d5d94d1d` |
| `00_brief/brief.yaml` | `15afec2988a83114` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = False, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 58/70, Mô tả YouTube 1742/5000, Chú thích TikTok 267/2200, Chú thích Reels 286/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn trong chữ đăng. |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.12 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 5 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920 trùng khung 0 của master (PKG-A05): cá mập Greenland lớn dưới băng, chữ móc 'sinh trước vua Quang Trung?' 80 px, nhãn loạt '#7'. Thu về 108×192 (/tmp/gl/th.png): chữ vàng trên tấm nền xanh đậm vẫn đọc được, cá mập rõ dáng. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Có con cá mập có thể đã sinh ra trước cả vua Quang Trung 🦈' (59 ký tự ≤ 70), khẳng định lạ có chữ 'có thể', trùng câu móc đầu video; video chứng minh bằng nghiên cứu Science 2016. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem: câu móc; tóm tắt đúng thứ tự video: không có giấy khai sinh → đốt sống mềm, lớn 1 cm/năm → lõi thuỷ tinh thể giữ cacbon năm sinh → dấu thử bom, 3/28 con nhỏ nhất → tính ngược → 5 m, ít nhất 272 năm, có thể gần 400 → teaser chim → lời kêu gọi giống video. 5 nguồn rút gọn không trùng tên. TikTok/Reels 1 câu móc, emoji vừa phải; hashtag ≤ 5 mỗi nền tảng. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án bỏ nhãn trong video và chữ đăng từ 08/12/2026, tự gắn nhãn AI bằng công cụ của nền tảng khi tải lên. Không tự tải lên nền tảng. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video khoa học về cá mập Greenland; không thương hiệu hay nhà tài trợ. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false theo brief (học sinh trung học và người lớn tò mò). UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Thử bom chỉ là mốc khoa học, không có hình bạo lực. |
