# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** ban-trung-sao-hoa
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-01T15:23:24+07:00 · **Chốt:** 2026-12-01T15:23:26+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:b2ed225b1413` |
| `10_final/video.mp4` | `b7010235b52f6675` |
| `01_script/script.yaml` | `c7484a1859560bd0` |
| `00_brief/brief.yaml` | `21a9c1bea669e9bb` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 55/70, Mô tả YouTube 4722/5000, Chú thích TikTok 528/2200, Chú thích Reels 505/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.20 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 16 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920, 198 KB, giống khung 0 của master (PKG-A05). Thu về 108×192 rồi xem (/tmp/b_th3.png): '24 KM/GIÂY' vàng to, 'SAO TÊN LỬA VẪN BẮN TRÚNG?' trắng trên dải xanh đậm viền vàng vẫn đọc rõ; Sao Hỏa cam lớn có vệt tốc độ và vòng bia, tên lửa bay tới theo đường chấm, Khỉ thắc mắc và logo — hiểu ngay chủ đề. Không ảnh thật, không logo NASA. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Hành tinh chạy 24 km/giây, sao tên lửa vẫn bắn trúng? 🚀' dài 55 ký tự (≤ 70), giữ đúng câu chủ dự án đặt; trùng câu trên ảnh bìa; có từ khoá người ta gõ ('tên lửa', '24 km/giây'). Video trả lời đủ bằng ba bí mật — không giật tít. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem (4.796 ký tự cả tiêu đề, nguồn, hashtag; dưới giới hạn 5.000). Mô tả mở bằng đúng câu móc của video, rồi tóm tắt đúng thứ tự ba bí mật với các con số trong video (30 km/giây, chừng 3 km/giây, gần 7 tháng, 472 triệu km, 203 ngày, 45°, 26 tháng, 3 lần nắn đường, chừng 8 km) và cú lật Sao Hỏa đuổi kịp tàu → câu hỏi bình luận → lời kêu gọi giống trong video. Không câu lặp, chính tả đúng; 16 nguồn rút gọn không trùng tên. TikTok/Reels: 1 câu móc + emoji vừa phải; đã sửa chú thích Reels từ 'Ba bí mật của NASA' thành 'Ba bí mật bất ngờ' vì lời đọc không nêu tên NASA. Hashtag ≤ 5 mỗi nền tảng, YouTube có #shorts. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine vieneu-mac. metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật khai báo nội dung AI trên YouTube, TikTok, Reels. Hình là minh hoạ 2D tự vẽ, không giả ảnh thật của tàu hay Sao Hỏa. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video khoa học về du hành vũ trụ; tên tàu Perseverance và nguồn NASA là dẫn chứng, không sản phẩm, thương hiệu hay nhà tài trợ. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học và người lớn tò mò, không nhắm trẻ dưới 13 tuổi. UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Nội dung khoa học, an toàn. |
