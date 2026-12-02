# Tool 09 — Mix âm thanh & ghép video (09_mix)

Ngày 28/11/2026. Chủ dự án duyệt thiết kế ngắn này (kể cả checklist mix v3).

## Ý định
- Ghép video câm đã duyệt (08) với giọng đọc và tiếng động thành video hoàn chỉnh để đăng Shorts, TikTok và Reels.
- Độ to theo chuẩn nền tảng, kèm phụ đề .srt.
- Người xem Shorts thường nghe bằng loa điện thoại hoặc tắt tiếng, nên **lời phải rõ nhất**. SFX chỉ điểm nhấn cho hình.

## Chủ dự án đã quyết (28/11/2026)
- **SFX tự tổng hợp bằng code.** Âm gốc 100%, không lo bản quyền hay Content ID, dựng lại ra y hệt.
- **Không dùng nhạc nền.** Tool vẫn để chỗ cho `music` trong timeline về sau, nhưng bản này không làm.
- **Phụ đề là file .srt riêng** tải lên kèm video, không in cứng vào hình.
- **Cách xây:** Python (numpy) trộn từng mẫu âm, ffmpeg chỉ đo độ to và ghép.

## Các cách đã cân nhắc
- **numpy trộn, ffmpeg chuẩn hoá và ghép** *(đã chọn)*: đặt âm chính xác tới từng mẫu, dễ test từng phần, tất định.
- **Dồn hết vào bộ lọc ffmpeg** (`aevalsrc`, `adelay`, `amix`): `amix` tự chia mức âm, âm ngẫu nhiên (lách tách, róc rách) khó viết và khó test. Loại.
- **Thư viện SFX tải về:** phải giữ giấy phép, dễ dính Content ID. Chủ dự án không chọn.

## Thiết kế

**Lệnh:** `python -m vp mix build|lint <dự án>`. Lệnh `build` yêu cầu cổng `render` mở.

**Kho SFX của kênh:**
- `vp/sfx.py` chứa các công thức tổng hợp tất định: mỗi công thức là một hàm `(params, seed) → mảng float 48 kHz mono`.
- Bản đầu có 5 công thức:
  - `pop`: sine trượt cao độ xuống, khoảng 80 ms, tắt nhanh;
  - `click`: tick ngắn khoảng 10 ms;
  - `whoosh`: nhiễu lọc dải quét tần số, phồng rồi tắt, khoảng 0,4 giây;
  - `crackle` (lách tách): chuỗi xung thưa ngẫu nhiên đã lọc, khoảng 0,8 giây;
  - `bubble` (róc rách): chuỗi bọt nước sine cao độ đi lên, ngẫu nhiên, khoảng 1,5 giây.
- `channels/<kênh>/sfx.yaml` ánh xạ **tên trong storyboard → công thức + tham số + mức âm**. Ví dụ "pop nhẹ" = `pop` với mức −4 dB so với "pop"; "nước chảy róc rách" = `bubble`. Tên không tra được thì `build` và `lint` báo lỗi nêu đúng tên đó, không bỏ qua trong im lặng.
- `python -m vp mix sfx <dự án>` dựng `09_mix/sfx/<tên>.wav` cho mọi tên dùng trong timeline, cộng một file nghe thử `sfx_preview.wav` (các âm cách nhau 0,5 giây) để duyệt bằng tai.

**Trộn:**
- **Giọng:** đặt các đoạn `04_voice/segments` vào đúng `start_frame` của timeline. Dùng chung logic với `07_presentation/audio/voice.wav`, viết lại bằng numpy và để 07 gọi cùng hàm.
- **SFX:**
  - Mỗi mục `timeline.sfx` bắt đầu tại mẫu `round(frame / fps × 48000)`. Sự kiện `enter` và `exit` đều đặt âm bắt đầu tại khung đã khoá.
  - `loop` chưa hỗ trợ: lint báo lỗi rõ ràng.
  - Mức âm: độ to của mỗi SFX (đo theo RMS có trọng số K) bằng độ to giọng − 8 LU + gain trong `sfx.yaml`.
  - Nếu SFX trùng lúc đang có lời, hạ thêm 4 dB.
  - Mỗi âm có fade 5 ms ở hai đầu để không click.
- **Toàn bài:** fade vào 10 ms, fade ra 250 ms ở cuối. Cuối là màn kết, lời đã dứt trước đó.
- **Độ to:** ffmpeg `loudnorm` 2 lượt, chế độ tuyến tính, mục tiêu −14 LUFS, đỉnh thực −1,5 dBTP (chừa 0,5 dB cho AAC vọt đỉnh). Đo lại trên file cuối (MIX-A02).
- **Xuất:**
  - AAC-LC 192 kbit/s, 48 kHz, stereo (hai kênh như nhau). Đây là định dạng nền tảng khuyên dùng.
  - Hình ghép bằng `-c:v copy`, **giữ nguyên từng bit** của `video_silent.mp4` đã duyệt.
  - Tiếng được độn hoặc cắt cho dài đúng `total_frames / fps`.
  - Ra file `09_mix/video.mp4`, có `+faststart`.
- **Lưu thêm:** `09_mix/stems/voice.wav` và `stems/sfx.wav` (trước khi chuẩn hoá) để nghe riêng khi duyệt.
- **Phụ đề:** chép `05_timeline/subtitles.srt` sang `09_mix/subtitles.srt`.
- **Manifest** `09_mix/manifest.json`:
  - hash của `video_silent.mp4` và timeline;
  - danh sách SFX đã đặt (tên, công thức, khung, mẫu, mức dB);
  - độ to đo được;
  - phiên bản ffmpeg.

**Checklist `mix` v3** (đổi checklist, chủ dự án duyệt cùng thiết kế này):
- MIX-A05 (mới, chặn): mọi SFX của timeline đã đặt vào bản mix đúng khung (theo manifest), không thiếu, không thừa.
- MIX-A06 (mới, chặn): `09_mix/subtitles.srt` trùng nội dung với `05_timeline/subtitles.srt`.
- MIX-A07 (mới, chặn): bản mix dựng từ đúng video 08 hiện tại (hash `video_silent.mp4` khớp manifest) và đúng timeline hiện tại.
- MIX-A08 (mới, nghiêm trọng): SFX không to hơn giọng, đo từ stems: độ to ngắn hạn lớn nhất của SFX ≤ độ to giọng − 3 LU. Đây là phần tự động của C03.
- Giữ A01–A04 và C01–C05.
  - Ghi chú vào C02: khi timeline không có nhạc, chấm đạt với bằng chứng "không dùng nhạc nền".
  - Ghi chú vào C03: nghe `sfx_preview.wav` và các mốc SFX.
- **Artifacts cổng:** `09_mix`, `05_timeline/timeline.yaml`, `08_render/manifest.json`, `@channels/khi-kham-pha/sfx.yaml`.

**Skill mới `vp-mix`** cho quy trình dựng và duyệt. Cập nhật README và CLAUDE.md.

## Không làm
- Nhạc nền.
- Phụ đề in cứng.
- Căn phụ đề theo từng từ.
- Bản stereo có định vị trái/phải.
- SFX lặp (`loop`).

## Để lại cho người xây
- Tham số cụ thể của từng công thức SFX (tần số, thời lượng), miễn nghe ra đúng tên và qua được tai chủ dự án.
- Cách đo độ to K-weighted trong numpy. Có thể gọi ffmpeg `ebur128` trên stem nếu gọn hơn.
