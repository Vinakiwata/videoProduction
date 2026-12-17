# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** sao-bien
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-17T21:07:53+07:00 · **Chốt:** 2026-12-17T21:09:08+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:f0ed313297b3` |
| `07_presentation/presentation.json` | `75bdcb4468c38f9d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 2173 khung = timeline (2173). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.1 dB (khung 1442, S04-04-a), trung bình 48.7 dB ≥ 40 dB; PSNR màu 36.1–41.8 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Render lại một phần: giữ nguyên 1943 khung đầu (tới keyframe 64,77 s, trước câu nối đổi lời ở ~65,8 s), chụp lại 230 khung cuối, ghép chép luồng. Trích khung mỗi giây từ 64 s (/tmp/tail.png): chỗ nối không giật, cảnh hải sâm và chữ 'phun cả ruột để thoát thân?' đúng, crossfade sang màn kết mượt. RND-A06 so PSNR khung mốc rải cả phần giữ lại và phần mới với trang 07 hiện tại: đạt. Không đoạn đứng hình > 4 s. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | Bitrate trung bình 1,43 Mbit/s (CRF 18; phần cuối mã hoá keyframe mỗi 1 giây). Phần đầu giữ nguyên byte của bản đã soi cỡ thật trước đó (gai sần, chân ống, màng dạ dày mịn, không vỡ khối). |
