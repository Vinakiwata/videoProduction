# Tool 08 — Render khung hình (08_render)

Ngày 28/11/2026. Chủ dự án duyệt thiết kế ngắn này.

## Ý định
Biến trang trình chiếu đã duyệt (07) thành video chưa có tiếng, đúng từng khung, để Tool 09 ghép tiếng. Trang 07 là bộ dựng duy nhất (quyết định của Tool 07): cái gì đã duyệt ở 07 phải ra đúng như vậy trong video.

## Các cách đã cân nhắc
- **Chụp tuần tự bằng bộ chụp của Tool 07, đẩy PNG thẳng vào ffmpeg** *(đã chọn)*: tất định, không tốn đĩa.
- Quay màn hình: không tất định, rớt khung. Loại.
- Ghi 1602 PNG ra đĩa rồi mới mã hoá: tốn khoảng 2 GB mà không lợi gì. Loại.

## Thiết kế
- **Lệnh:** `python -m vp render build <dự án>`. Yêu cầu cổng `presentation` mở.
- **Chụp:** `vp/js/render.mjs` mở `07_presentation/index.html?render=1` ở đúng khung `presentation.json.canvas`, tua `vp.seek(f)` lần lượt f = 0…total_frames−1. Mỗi khung chụp PNG rồi ghi ra stdout theo kiểu image2pipe. Có lỗi JS (`vp.errors`) thì dừng và báo.
- **Mã hoá:** ffmpeg `-f image2pipe -framerate <fps> -i -`, `libx264 -crf 18 -preset veryfast -pix_fmt yuv420p`.
  - Đổi màu theo BT.709 (`scale=out_color_matrix=bt709:out_range=tv`) và gắn nhãn `-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv`.
  - Thêm `-movflags +faststart`.
  - Ra file `08_render/video_silent.mp4`.
- **Bản xem nhanh:** `08_render/preview_voice.mp4` = video + `07_presentation/audio/voice.wav` (AAC). Chỉ để xem trên điện thoại; bản mix thật là việc của Tool 09.
- **Manifest** `08_render/manifest.json`: `build_hash` của 07, số khung, fps, kích thước, CRF, thời gian dựng.
- **Checklist `render` v3** (chủ dự án duyệt cùng thiết kế):
  - RND-A05 (thay RND-C01): số khung đếm bằng ffprobe = `timeline.total_frames`.
  - RND-A06 (mới): giải mã khung mốc của tờ kiểm 07 từ MP4, so với ảnh chụp lại cùng khung từ trang 07, **PSNR độ sáng** ≥ 40 dB. *Sửa ngày 28/11/2026, chủ dự án duyệt:* ban đầu đo PSNR màu, nhưng yuv420p chỉ giữ màu ở 1/4 độ phân giải nên kể cả mã hoá không mất dữ liệu cũng chỉ đạt 36,7 dB ở màn kết.
  - RND-A07 (mới): video dựng từ đúng bản 07 hiện tại (`build_hash` khớp).
  - Giữ C02 (màu, độ nét bằng mắt) và C03 (vỡ khối).
- **Artifacts cổng:** `08_render`, `07_presentation/presentation.json`.

## Để lại cho người xây
- Mã nguồn chụp dùng chung với `capture.mjs` khi hợp lý.
- Ngưỡng PSNR độ sáng 40 dB: video mẫu đạt 47–50 dB. Thấp hơn nghĩa là sai khung, mờ hoặc vỡ khối.

## Render lại một phần (17/12/2026, chủ dự án yêu cầu)
- Sửa nhỏ (đổi một câu, một hình ở cuối video) không phải chụp lại cả video.
- Mỗi lần render ghi `08_render/render_snapshot.json`: dấu vân tay phần chung (canvas, font, mã player) và từng khung hình (nội dung khung + byte mọi hình nó dùng).
- Lần sau, `render build` so dấu vân tay → khung đổi đầu tiên N (lùi thêm độ dài chuyển cảnh + 1 khung). Phần chung đổi → dựng lại toàn bộ.
- Lấy keyframe K ≤ N của video cũ, chép luồng khung 0…K−1, chỉ chụp lại K…hết rồi ghép (concat, GOP đóng của x264). Mã hoá đặt keyframe mỗi 1 giây (`-g fps`) để luôn có chỗ cắt gần.
- `manifest.json` ghi `reused_frames`. `--full` buộc dựng lại toàn bộ.
- Cổng 08 không đổi: RND-A05 đếm khung, RND-A06 so PSNR khung mốc rải khắp video (cả phần giữ lại) với trang 07, RND-A07 build_hash.
