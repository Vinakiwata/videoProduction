# Tool 11 — Đóng gói xuất bản (11_package)

Ngày 29/11/2026. Chủ dự án duyệt thiết kế ngắn này (kể cả checklist package v2) ngày 29/11/2026.

## Ý định
- Gom đủ mọi thứ chủ dự án cần để tự tải video lên YouTube Shorts, TikTok và Reels, không phải nghĩ thêm:
  - video;
  - ảnh bìa;
  - phụ đề;
  - tiêu đề, mô tả hay chú thích cho từng nền tảng;
  - nhãn AI;
  - các lựa chọn khi tải lên (dành cho trẻ em, khai báo AI, quảng cáo).
- Kiểm bằng cổng `package`.

## Hiện trạng và vì sao phải đổi checklist
Checklist `package` v1 viết cho video YouTube ngang dài, nên lệch với video dọc 9:16:
- thumbnail 1280×720 (sai: Shorts dùng ảnh dọc);
- chapters theo mốc (Shorts không hỗ trợ chapters).

Thông tin nền tảng đã tra (29/11/2026):
- **Thumbnail Shorts:** YouTube cho tải thumbnail tuỳ chỉnh cho Shorts, hiện chỉ trên YouTube Studio máy tính và tài khoản phải được xác minh. Nếu không có quyền này thì chọn khung video. Video đã có sẵn khung ảnh bìa 1 giây đầu (chủ dự án chọn 28/11).
- **Khai báo AI trên YouTube:** bắt buộc với nội dung AI trông như thật, không bắt buộc với hoạt hình. Luật Trí tuệ nhân tạo 134/2025/QH15 yêu cầu gắn nhãn, nên vẫn bật "AI use".
- **TikTok:** khuyến khích nhãn "AI-generated" cho nội dung AI, bắt buộc khi trông như thật. Vẫn bật.

## Các cách đã cân nhắc
- **Claude soạn `metadata.yaml` (nội dung chữ); tool kiểm và xuất file chữ cho từng nền tảng + hướng dẫn tải lên** *(đề xuất)*. Chữ đăng do người (Claude và chủ dự án) viết và duyệt; máy lo phần đo đếm, nhãn bắt buộc, nguồn, ghi công.
- **Tự động tải lên bằng API/trình duyệt:** cần đăng nhập tài khoản kênh, và mỗi lần đăng là hành động công khai không rút lại được. Không làm ở bản này. Chủ dự án tự tải theo `UPLOAD.md`. Nếu muốn, Claude có thể làm hộ bằng trình duyệt khi được cho phép từng lần.
- **Sinh mô tả hoàn toàn tự động từ kịch bản:** chữ khô, dễ lặp. Loại.

## Thiết kế
**Lệnh:** `python -m vp package init|build|lint <dự án>`. Lệnh `build` yêu cầu cổng `final` mở.

**`package init`** tạo `11_package/metadata.yaml` nháp:
- điền sẵn từ brief, kịch bản và kênh;
- chỗ cần viết ghi `TODO`;
- Claude viết phần chữ.

Khung `metadata.yaml`:
```yaml
language: vi
made_for_kids: false            # + made_for_kids_reason (từ brief.audience)
ai_disclosure: true             # bật "AI use" (YouTube), nhãn "AI-generated" (TikTok), nhãn AI (Instagram)
paid_promotion: false           # từ brief.is_advertising
youtube:  {title, description, hashtags[≤ 3 hiện trên tiêu đề], category: Education}
tiktok:   {caption, hashtags}
reels:    {caption, hashtags}
```

**`package build`** ghi ra `11_package/`:
- `video.mp4`: chép byte từ `10_final`;
- `subtitles.vi.srt`;
- `thumbnail.jpg`: 1080×1920, JPEG chất lượng cao, < 2 MB, lấy từ ảnh bìa khung 0 (`08_render/thumbnail.png`);
- `youtube.txt`, `tiktok.txt`, `reels.txt`: chữ dán thẳng khi tải lên. Tool tự nối vào cuối mỗi file:
  - dòng nhãn AI: `brand.ai_disclosure.text` + "(VieNeu-TTS)";
  - nguồn tham khảo từ `script.sources` (riêng YouTube có link đầy đủ);
  - ghi công tài nguyên: font Be Vietnam Pro (SIL OFL), SFX và hình tự tạo;
- `UPLOAD.md`: từng bước cho từng nền tảng (chọn thumbnail, bật nhãn AI, dành cho trẻ em: Không, phụ đề, lịch đăng gợi ý);
- `package_manifest.json`: mã băm master và các file.

**Checklist `package` v2** (đổi checklist, chủ dự án duyệt cùng thiết kế):
- **Tự động:**
  - PKG-A01 (chặn): đủ file.
  - PKG-A02 (chặn): `metadata.yaml` đúng khung, không còn `TODO`.
  - PKG-A03 (nghiêm trọng): giới hạn chữ — tiêu đề YouTube ≤ 70 ký tự; mô tả YouTube ≤ 5000; chú thích TikTok ≤ 2200 và Reels ≤ 2200 (Instagram giới hạn 2200, giữ chung để dán được cả hai).
  - PKG-A04 (chặn): mọi file chữ của nền tảng có dòng nhãn AI; `ai_disclosure: true` khi kênh có `brand.ai_disclosure`.
  - PKG-A05 (nghiêm trọng): thumbnail dọc đúng khung brief, < 2 MB, giống khung 0 của master (PSNR độ sáng ≥ 35 dB).
  - PKG-A06 (nghiêm trọng): mọi nguồn trong `script.sources` có trong `youtube.txt`.
  - PKG-A07 (chặn): video và phụ đề trùng byte với `10_final`; gói dựng từ đúng master hiện tại.
- **Giữ, sửa lời cho dọc:**
  - C01: thumbnail đọc được ở cỡ nhỏ, thu về 108×192;
  - C02: tiêu đề trung thực, có từ khoá;
  - C03: mô tả có tóm tắt và nguồn (bỏ yêu cầu chapters cho Shorts);
  - C04: nhãn AI — phần phán đoán: dòng chữ rõ, đúng sự thật;
  - C05: quảng cáo, na khi không quảng cáo;
  - C07: dành cho trẻ em.
- **Bỏ** C06 (phụ đề) vì A07 đã kiểm tự động.
- **Artifacts:** `11_package`, `10_final/video.mp4`, `01_script/script.yaml`, `00_brief/brief.yaml`.

**Skill mới `vp-dong-goi`** (quy trình soạn chữ đăng: móc tò mò trong ≤ 70 ký tự, không câu view sai nội dung, hashtag ít mà trúng). Cập nhật README và CLAUDE.md.

## Không làm
- Tự động tải lên hay lên lịch đăng.
- Thumbnail ngang 1280×720 (chỉ cần khi có bản video ngang).
- Bản dịch tiếng nước ngoài.

## Để lại cho người xây
- Câu chữ của `UPLOAD.md`.
- Cách xuất JPEG (chất lượng, miễn < 2 MB).
- Bộ hashtag gợi ý.
