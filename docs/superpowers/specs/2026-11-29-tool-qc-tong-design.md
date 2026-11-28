# Tool 10 — QC tổng (10_final) + nhãn nội dung AI

Ngày 29/11/2026. Chủ dự án duyệt thiết kế ngắn này (kể cả checklist design v7 và final v3).

## Ý định
- Lần kiểm cuối trước khi đóng gói: nhìn như người xem, đo như kỹ thuật viên.
- Người chấm (Claude và chủ dự án) phải có **hồ sơ đo được** cho từng mục phán đoán, không chấm cảm tính:
  - nội dung đúng kịch bản;
  - không đoạn "chết";
  - chữ đọc được trên điện thoại;
  - nhãn AI;
  - bảng điểm 5 tiêu chí.
- Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo 134/2025/QH15 (hiệu lực 01/3/2026). Giọng VieNeu-TTS là giọng AI.

## Chủ dự án đã quyết (29/11/2026)
- **Nhãn AI trên hình + trong mô tả:**
  - Dòng "Giọng đọc tạo bằng AI" ở màn kết. Nhãn đi theo video kể cả khi bị tải về đăng lại.
  - Nhãn trong mô tả và khai báo "nội dung AI" khi tải lên, ở Tool 11.

## Các cách đã cân nhắc
- **Master = bản mix 09 chép nguyên byte; Tool 10 dựng hồ sơ QC + mục kiểm tự động** *(đã chọn)*. Bản đăng chính là bản đã nghe duyệt ở 09.
- Nén lại master theo thông số khác: mất chất lượng, không lợi gì vì 09 đã đúng chuẩn nền tảng. Loại.
- QC tay không có hồ sơ: không để lại bằng chứng, khó so lần sau. Loại.

## Thiết kế

### 1. Nhãn AI (công đoạn 02 → 09)
- **`channel.yaml` của kênh có khoá mới `ai_disclosure`:**
  - `text: "Giọng đọc tạo bằng AI"`;
  - `font_px: 48`;
  - `where: end_card`.
  - Kênh không dùng giọng AI thì bỏ khoá này.
- **Storyboard dự án mẫu, màn kết S05-02-a:**
  - Thêm phần tử chữ e5 (kiểu label, 48 px, trắng trên tấm nền của kênh) ở đáy vùng an toàn (y ≈ 71–75,5%).
  - Nút ĐĂNG KÝ nhích lên 1,5% để đủ chỗ.
  - Chữ hiện cùng lúc với lời cảm ơn và đứng tới hết video.
- **Checklist `design` v7 (đổi checklist, chủ dự án duyệt cùng thiết kế):** thêm DSN-A12 (chặn, tự động).
  - Khi kênh có `ai_disclosure`, khung hình cuối phải có phần tử chữ đúng `text` đó.
  - Cỡ chữ ≥ `font_px`, nằm trong vùng an toàn.
  - Phần tử đó phải hiện ≥ 2 giây trước khi hết video. Đo ở timeline thì quá muộn cho cổng design, nên ở đây ước theo span và thời lượng ước của đoạn; TML kiểm lại bằng mốc thật.
- Dựng lại 02 → 09 theo đúng các cổng như mọi lần.

### 2. Tool 10
**Lệnh:** `python -m vp final build|lint <dự án>`. Lệnh `build` yêu cầu cổng `mix` mở.

**Master:** chép `09_mix/video.mp4` → `10_final/video.mp4` và `09_mix/subtitles.srt` → `10_final/subtitles.srt` (chép byte, không mã hoá lại).

**Hồ sơ QC** `10_final/qc/`:
- `contact.png`: một ảnh mỗi 2 giây trên toàn video, có ghi mốc giây. Để xem một lượt (C02) và nhịp (C03).
- `mobile.png`: khung giữa của mọi khung hình có chữ, thu về **rộng 400 px** như màn hình điện thoại. Để soi chữ (C04).
- `activity.json` + `activity.png`: mức thay đổi hình theo thời gian.
  - Đo bằng hiệu điểm ảnh giữa hai khung cách nhau 0,1 giây, ở bản thu nhỏ.
  - Đánh dấu đoạn dài nhất không có thay đổi đáng kể. Ngưỡng "đáng kể" do người xây chọn và ghi vào file.
  - Đánh dấu các mốc có lời bắt đầu (thông tin mới) từ timeline.
- `script_diff.md`: chữ phụ đề ghép theo từng đoạn so với `01_script/script.yaml`; liệt kê từng câu thiếu, thừa hay khác chữ.
- `qc_manifest.json`:
  - mã băm master;
  - mã băm bản 09 đã chép;
  - số đo độ to;
  - đoạn tĩnh dài nhất;
  - kết quả so kịch bản.

**Checklist `final` v3** (đổi checklist, chủ dự án duyệt cùng thiết kế):
- Giữ A01–A06 và C01–C06.
- **FIN-A07 (mới, chặn):** master trùng byte với `09_mix/video.mp4` và phụ đề trùng `09_mix/subtitles.srt`, tức bản đăng đúng là bản đã duyệt mix.
- **FIN-A08 (mới, chặn):** `script_diff` không có câu thiếu, thừa hay khác chữ. Đây là phần tự động của C01.
- **FIN-A09 (mới, nghiêm trọng):** không đoạn nào > 8 giây vừa không có thay đổi hình đáng kể vừa không có lời mới. Đây là phần tự động của C03.
- **FIN-A10 (mới, chặn):** hồ sơ QC dựng từ đúng master hiện tại (mã băm khớp `qc_manifest`).
- **Ghi chú vào C05:** nhãn trên hình kiểm bằng `mobile.png`/khung cuối; nhãn mô tả kiểm ở cổng `package`.
- **Artifacts cổng:** `10_final`, `09_mix/manifest.json`, `01_script/script.yaml`.

**Skill mới `vp-qc-tong`.** Cập nhật README và CLAUDE.md.

## Không làm
- Nhận dạng giọng nói (ASR) để so lời. Phụ đề đã khoá theo từng đoạn giọng thật và được nghe duyệt ở 04/09.
- Đóng gói, tiêu đề, mô tả, ảnh bìa YouTube: việc của Tool 11.

## Để lại cho người xây
- Cỡ lưới của tờ khung hình.
- Cách vẽ biểu đồ thay đổi hình.
- Ngưỡng "thay đổi đáng kể", miễn ghi vào `activity.json` và hiệu chỉnh trên dự án mẫu: cảnh mưa phải là động, màn kết đứng yên phải là tĩnh.

## Bổ sung 29/11/2026 — vị trí nhãn AI (chủ dự án chọn)
- Nhãn là một dòng nhỏ, không nổi bật, **sát mép dưới khung**: `brand.ai_disclosure: {font_px: 30, where: bottom_edge}`, đặt ở khoảng 96% chiều cao, có tấm nền của kênh (chữ trắng không nền trên #0078E0 chỉ đạt 4,41:1).
- Nằm dưới vùng an toàn, nên khi xem trong ứng dụng có thể bị chú thích/nút che; nhãn trong mô tả và công tắc "nội dung AI" khi tải lên (Tool 11) là phần người xem trong app thấy. Chủ dự án đã được báo đánh đổi này và chọn.
- DSN-A12 kiểu `bottom_edge`: đáy hộp ≥ 90% chiều cao, trong khung, cỡ ≥ font_px; dòng này miễn DSN-A07 và DSN-A08.
