---
name: vp-giong-doc
description: Dùng khi cần tạo, nhập, sửa hoặc duyệt giọng đọc cho video trong repo này (công đoạn 04_voice) — bằng VieNeu-TTS hoặc file người tự thu — kể cả hiệu chỉnh tốc độ đọc của kênh và đưa giọng về animatic.
---

# Giọng đọc (04_voice)

1. `python -m vp gate projects/<dự án> animatic` phải báo MỞ.
2. **Chọn nguồn giọng:**
   - **VieNeu-TTS** (mặc định). Cần mạng ở lần đầu để chạy `pip install vieneu` và tải mô hình.
     `python -m vp voice synth projects/<dự án>`. Mặc định đọc 2 lượt mỗi đoạn và chọn lượt tốt hơn. Giọng lấy từ `brand.voice`.
   - **VieNeu-TTS chạy trên máy chủ dự án (cách đang dùng, từ 29/11/2026):**
     - `python -m vp voice kit projects/<dự án> --takes 3` tạo `04_voice/bo_giong/<dự án>_bo_giong.zip`:
       - `doan_giong.json`: các câu đã áp phát âm, tách câu đúng như `voice synth`;
       - `tao_giong.py`: chạy trên Mac, đọc mỗi câu 3 lượt, chạy tiếp được khi bị ngắt, có `--only`;
       - `HUONG_DAN.md`: hướng dẫn cho chủ dự án.
     - Gửi zip cho chủ dự án. Họ giải nén vào `~/Documents/DEV_WORK_SUB/VieNeu-TTS/videoproduction/`, chạy `tao_giong.py`, rồi gửi lại `<dự án>_giong.zip`.
     - `python -m vp voice nhap projects/<dự án> <dự án>_giong.zip`:
       - thiếu câu, hay kịch bản đổi sau khi gửi bộ → từ chối (gửi bộ mới);
       - bản cũ được giữ ở `recordings_cu/`.
     - Rồi chạy `python -m vp voice synth projects/<dự án> --engine recording --takes 3 --source-name vieneu-mac`.
   - **Người tự thu.** `python -m vp voice sheet projects/<dự án>` tạo `04_voice/recording_sheet.md`.
     Gửi phiếu này cho người đọc. Nhận lại file `<mã đoạn>.m4a/.wav/.mp3` vào `04_voice/recordings/`, rồi chạy
     `python -m vp voice synth projects/<dự án> --engine recording`.
3. Tool tự áp phát âm, cắt lặng, chuẩn −16 LUFS, đo thời lượng và chất lượng, rồi ghi `voice_manifest.yaml` và `voice_full.wav`.
   Đoạn nào lỗi thì tạo lại riêng đoạn đó: `--only S02-01,S04-03`.
4. **Nghe thật từng đoạn** trước khi giao duyệt: đọc sót hay sai chữ, phát âm tên riêng, tạp âm, ngữ điệu.
   Lỗi phát âm thì thêm vào `meta.pronunciation` của kịch bản. Việc này làm thay đổi kịch bản, nên cổng `script` phải duyệt lại.
5. `python -m vp voice calibrate projects/<dự án> --apply` ghi tốc độ đọc thật vào hồ sơ kênh.
6. **Duyệt lại nhịp với giọng thật:**
   - `python -m vp voice to-animatic projects/<dự án>`
   - `python -m vp animatic build projects/<dự án>`
   - duyệt lại cổng `animatic`
   - sau đó duyệt cổng `voice` bằng skill `vp-kiem-duyet`.

## Giọng kênh Khỉ Khám Phá (từ 28/11/2026)
- **Giọng:** preset VieNeu v3 Turbo **Xuân Vĩnh**, nâng **+2,5 nửa cung** (`brand.voice_pitch_semitones`) cho giống bạn nam khoảng 15 tuổi (đo ~107 → ~123 Hz). Dây chuyền tự nâng tông bằng rubberband (dịch cả formant), không đổi độ dài. VOI-A01 chặn nếu manifest nâng tông khác bộ nhận diện.
- **Văn phong:** nghiêm túc vừa phải, thân thiện, không tiếng lóng. Chủ dự án đã thử bản dí dỏm và chọn bỏ.
- **Mỗi câu tạo 3 lượt.** Khi chọn lượt, dây chuyền xét:
  - tốc độ gần mức đã hiệu chỉnh của kênh (`target_speed`: đọc brief, nếu không có thì đọc channel);
  - cao độ gần trung vị của cả bài, để giọng đồng nhất (`pitch_spread_semitones` trong manifest).
- `voice synth` mặc định **cân tốc độ ±12%**: đoạn lệch nhiều được chỉnh nhẹ, tối đa ±10%, giữ cao độ. Dùng `--even-speed 0` để tắt.
- Sau mỗi lần đổi giọng hoặc đổi lời, chạy `voice calibrate --apply`, rồi `script estimate`. Thứ tự cổng: script → design → animatic (theo ước tính) → `voice synth` → `voice to-animatic` → animatic → voice (chủ dự án nghe) → timeline.

