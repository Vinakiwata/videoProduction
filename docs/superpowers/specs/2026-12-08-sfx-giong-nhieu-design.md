# SFX "giọng nhiễu" (noise-vocoded speech) cho video ảo giác âm thanh

**Ý định:** video tương tác về ảo giác nghe (não "nghe ra" chữ theo dòng chữ vừa đọc) cần phát cùng một đoạn âm thanh đã xoá chi tiết nhiều lần, không có phụ đề lộ đáp án. Âm này phải tự tạo bằng code từ giọng của chính video (không dùng bản ghi của nghiên cứu khác — bản quyền).

**Cách làm (chọn):** thêm công thức SFX `vocoded` vào `vp/sfx.py`.
- Tên trong storyboard có hậu tố nguồn: `giọng nhiễu: S03-04` → tra kho bằng phần trước dấu `:`, nguồn là đoạn giọng `S03-04` của timeline.
- `vocoded`: chia nguồn thành `bands` dải (log, 100–6000 Hz), lấy đường bao từng dải (chỉnh lưu + lọc thấp `env_hz`), nhân với ồn trắng cùng dải (hạt giống `seed`), cộng lại. Giữ nhịp và độ to theo thời gian, xoá cao độ và phần lớn âm sắc — người nghe lần đầu khó hiểu, đọc chữ rồi nghe lại thì "nghe ra".
- `sfx.synth(entry, source=None)`; công thức cần nguồn mà thiếu → `SfxError`. `mix.sfx_stem(..., project=None)` và `mix_tools.build_sfx` đọc nguồn từ `tl["voice"]`.
- Mức âm theo luật SFX sẵn có (giọng − 8 LU + `gain_db`, MIX-A08 ≤ giọng − 3 LU); đặt trong đoạn `silent` của kịch bản nên không có phụ đề và không bị hạ khi trùng lời.

**Cách khác đã bỏ:** loại đoạn kịch bản mới "audio" (đổi schema kịch bản, timeline, phụ đề, QC — quá rộng cho một video); file âm thanh ngoài (trái luật kho SFX tự tổng hợp).

**Không làm:** sine-wave speech (cần dò formant), nhạc nền.
