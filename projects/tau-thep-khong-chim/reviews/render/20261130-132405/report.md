# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-11-30T13:24:05+07:00 · **Chốt:** 2026-11-30T13:24:53+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:05ac350ca20f` |
| `07_presentation/presentation.json` | `5cff4ec148cf3368` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 2877 khung = timeline (2877). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.2 dB (khung 2816, S06-02-a), trung bình 49.8 dB ≥ 40 dB; PSNR màu 33.8–40.5 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích khung từ MP4 (scale in_color_matrix=bt709) ở 2 / 8 / 26 / 33 / 48 / 62 / 78 / 85 s, xếp thành /tmp/r_all.png rồi so với contact.png của 07. Khớp từng khung: cốc nước + đinh đang rơi (2 s), lưới 500 máy bay trên tàu (8 s), cân 'Ác-si-mét tìm ra' (26 s), hai lực + 'sức nặng' (33 s), khối thép cạnh tàu 'thép đặc: cạnh 29 m' (48 s), vạch tải trọng + 'tới vạch: dừng' (62 s), tàu 16 khoang chúi có tảng băng (78 s), thuyền giấy bạc trong chậu (85 s). Chữ hai dòng ngắt đúng storyboard ('16 khoang, chịu được 4 / thủng 5 khoang: chìm'). RND-A06 PSNR độ sáng ≥ 40 dB ở mọi khung mốc. Đã render lại sau khi thu nhỏ máy bay trong lưới 500 máy bay (soi cỡ thật thấy chồng nhau thành cột); bản mới tách rời từng chiếc. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18 (preset veryfast), H.264 yuv420p BT.709, 2877 khung (95,9 s), bitrate trung bình 0,77 Mb/s (mảng phẳng nhiều). Soi vùng cắt cỡ thật 700×500 ở hai cảnh nhiều chi tiết nhất (/tmp/crops.png, /tmp/crop2.png): lưới 500 máy bay nhỏ (8 s) từng chiếc sắc nét, không nhoè; mặt cắt tàu trên nước có sóng, bọt, tia sáng (48,5 s) mép sạch, không vỡ khối. RND-A04 đạt: không đoạn đứng hình > 4 giây. |
