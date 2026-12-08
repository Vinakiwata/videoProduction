---
name: vp-mix
description: Dùng khi cần mix âm thanh, ghép giọng + tiếng động với video, hoặc duyệt bản mix (09_mix) cho video trong repo này — SFX tự tổng hợp, chuẩn −14 LUFS, phụ đề .srt, ghép với video câm 08 đã duyệt.
---

# Mix âm thanh & ghép video (09_mix)

Lời phải rõ nhất: người xem Shorts nghe bằng loa điện thoại hoặc tắt tiếng. SFX chỉ là điểm nhấn cho hình, không bao giờ to hơn giọng.
Thiết kế: `docs/superpowers/specs/2026-11-28-tool-mix-design.md`.
Theo quyết định của chủ dự án: SFX tự tổng hợp bằng code, không dùng nhạc nền, phụ đề là file .srt riêng.

1. `python -m vp gate projects/<dự án> render` phải báo MỞ.
2. **Tiếng động:** mọi tên SFX của timeline phải có trong `channels/<kênh>/sfx.yaml`.
   - Thiếu tên thì thêm một dòng: `name` đúng chữ trong storyboard, `recipe` thuộc pop, click, whoosh, crackle, bubble; `gain_db`; `seed`.
   - Cần âm mới thì thêm công thức vào `vp/sfx.py`, kèm test.
   - `python -m vp mix sfx projects/<dự án>` → nghe `09_mix/sfx_preview.wav`: từng âm nghe ra đúng tên, không chói, không click ở hai đầu.
3. `python -m vp mix build projects/<dự án>`:
   - giọng và SFX đặt đúng mẫu theo khung của timeline;
   - SFX ở mức giọng − 8 LU + `gain_db`, hạ thêm 4 dB khi trùng lời;
   - toàn bài fade vào 10 ms, fade ra 250 ms;
   - chuyển stereo **trước** loudnorm 2 lượt (−14 LUFS, đỉnh −1,5 dBTP). BS.1770 cộng công suất hai kênh, đo bản mono sẽ to sai 3 LU;
   - AAC 192 kbit/s 48 kHz, hình ghép `-c:v copy` (giữ nguyên từng bit của bản 08 đã duyệt);
   - chép phụ đề 05; ghi `stems/voice.wav`, `stems/sfx.wav` và `manifest.json`.
4. `python -m vp mix lint projects/<dự án>` phải báo SẠCH (A01–A08).
   - Dựng lại 08 hay timeline thì phải mix lại (A07).
   - A08 đo SFX to nhất (cửa sổ 0,4 giây) ≤ giọng − 3 LU.
5. **Tự nghe trước khi giao:**
   - 2 giây đầu (ảnh bìa im lặng → câu đầu) và 2 giây cuối;
   - từng mốc SFX trong manifest (giây = khung / fps): đúng lúc hình xuất hiện, không đè từ khoá;
   - so ≥ 10 dòng phụ đề với lời đọc, kể cả dòng đầu và dòng cuối.
6. **Gửi chủ dự án nghe trên điện thoại:** `09_mix/video.mp4` và `sfx_preview.wav`.
   - Chép sang máy họ qua file đã gửi (`fileUuid`), so mã băm luồng (`ffmpeg -map 0:a -c copy -f streamhash`).
   - Chỉ ghi vào `~/Documents/DEV_WORK_SUB/VieNeu-TTS/`.
7. Duyệt bằng `vp-kiem-duyet`, công đoạn `mix`. MIX-C02 (nhạc): không dùng nhạc nền thì chấm đạt với bằng chứng "không dùng nhạc nền".
