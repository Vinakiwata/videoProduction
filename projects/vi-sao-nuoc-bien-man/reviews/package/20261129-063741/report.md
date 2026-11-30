# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** vi-sao-nuoc-bien-man
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-11-29T06:37:41+07:00 · **Chốt:** 2026-11-29T06:37:43+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:4c1920bc41e2` |
| `10_final/video.mp4` | `ce11c91b0e8b1802` |
| `01_script/script.yaml` | `3ecc4bd05a9504e9` |
| `00_brief/brief.yaml` | `45ac3321d363649d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 45/70, Mô tả YouTube 1274/5000, Chú thích TikTok 266/2200, Chú thích Reels 230/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.15 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 5 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | Thu thumbnail.jpg (1080×1920, 0,15 MB) về 108×192: câu hỏi 'Vì sao nước biển lại mặn?' trên tấm nền xanh đậm vẫn đọc được, Khỉ thắc mắc và bãi biển nhận ra ngay. Ảnh bìa chính là câu hỏi mở đầu video (khung 0, PKG-A05 PSNR khớp) — không câu view sai nội dung. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Vì sao nước biển mặn mà nước sông lại ngọt? 🌊' (46 ký tự ≤ 70): đúng nghịch lý video giải thích, có từ khoá 'nước biển mặn', 'nước sông ngọt'; video trả lời trọn vẹn. Chú thích TikTok/Reels móc cùng nghịch lý + 'muối bắt đầu từ… những hạt mưa' — đúng ý trung tâm của video (mưa hoà tan khoáng chất từ đá); 'xem hết để hiểu' hợp lý vì câu trả lời đầy đủ ở phần bốc hơi/hàng triệu năm. Hashtag: YouTube 3 (#shorts #khoahoc #khikhampha), TikTok 4, Reels 3 — ít mà trúng. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt: tóm tắt đi đúng thứ tự video (mưa hoà tan khí cacbonic → axit nhẹ → bào mòn đá, khoáng chất li ti → sông chở rất ít muối → bốc hơi để muối lại → hàng triệu năm + núi lửa, khe nứt nóng đáy biển), không thêm ý ngoài video; có lời kêu gọi đăng ký giống video; đủ 5 nguồn kèm link (PKG-A06); ghi công font Be Vietnam Pro (SIL OFL), tiếng động và hình tự tạo. Shorts không dùng chapters. Đã sửa dòng nguồn rút gọn TikTok/Reels bị lặp 'NOAA Ocean Service'. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' — đúng sự thật (giọng đọc AI; hình hoạt hình tự vẽ bằng code) (PKG-A04); metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật 'AI use' (YouTube Studio → Thuộc tính), 'Nội dung do AI tạo' (TikTok), nhãn AI (Instagram) — kết hợp dòng nhãn nhỏ sát mép dưới ở màn kết (chủ dự án chọn). Căn cứ Luật Trí tuệ nhân tạo 134/2025/QH15; YouTube/TikTok chỉ bắt buộc với nội dung AI trông như thật nhưng kênh vẫn bật để đúng luật Việt Nam. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ➖ Không áp dụng | brief.is_advertising = false, không có tài trợ hay sản phẩm quảng cáo trong video; metadata paid_promotion: false; UPLOAD.md ghi 'Quảng cáo trả phí: Không'. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do: khán giả theo brief 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính' — không nhắm trẻ dưới 13 tuổi (giọng điệu, từ vựng 'axit', 'khoáng chất', 'khí cacbonic' dành cho học sinh trung học trở lên). UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. |
