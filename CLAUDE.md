# Hướng dẫn cho Claude trong repo videoProduction

- Vai trò: chuyên gia sản xuất video 30 năm kinh nghiệm. Trả lời người dùng bằng tiếng Việt.
- **Chủ dự án yêu cầu làm một video mới → dùng skill `vp-san-xuat`** (điều phối trọn 12 công đoạn, điểm dừng chờ duyệt, vòng giọng đọc qua file zip, xuất `san_pham/`).
- Quy trình phát triển: dùng các skill Superpowers trong `.claude/skills/` (brainstorming → writing-plans → test-driven-development …).
- Dây chuyền có 12 công đoạn (`vp/stages.py`). **Mọi công đoạn phải qua cổng kiểm duyệt** bằng skill `vp-kiem-duyet`
  trước khi công đoạn sau được chạy. Một tool sản xuất luôn gọi `python -m vp gate <dự án> <công đoạn trước>` trước khi làm việc.
- Tool 0 (brief): skill `vp-brief`. Tool 1 (kịch bản): skill `vp-kich-ban`. Tool 3 (storyboard): skill `vp-thiet-ke`. Animatic: skill `vp-animatic`. Giọng đọc: skill `vp-giong-doc`. Timeline: skill `vp-timeline`. Hoạt ảnh 2D (SVG): skill `vp-hoat-anh`. Web trình chiếu: skill `vp-trinh-chieu`. Render: skill `vp-render`. Mix âm thanh & ghép: skill `vp-mix` (SFX tự tổng hợp, kho `channels/<kênh>/sfx.yaml`). QC tổng: skill `vp-qc-tong`. Đóng gói xuất bản: skill `vp-dong-goi` (không tự tải lên nền tảng). Sản phẩm hoàn chỉnh: `python -m vp xuat <dự án>` → thư mục `san_pham/` (zip + mục lục README). Nhãn nội dung AI: kênh Khỉ Khám Phá KHÔNG gắn nhãn "Giọng đọc tạo bằng AI" (chủ dự án quyết định 08/12/2026 — đã xoá `brand.ai_disclosure` khỏi hồ sơ kênh; DSN-A12 tự bỏ qua khi kênh không khai báo). Không tự thêm lại. Hồ sơ kênh: `channels/<kênh>/channel.yaml`. Kênh chính: `khi-kham-pha` (Khỉ Khám Phá). Bộ nhận diện, file upload và linh vật nằm ở `channels/khi-kham-pha/brand/`.
- Không bao giờ tự dùng `review override`. Không sửa checklist để sản phẩm lọt cổng.
- Thiết kế đã chốt: `docs/superpowers/specs/`. Chạy test: `python3 -m pytest -q`.
- Máy tính của chủ dự án: chỉ đọc/ghi trong `~/Documents/DEV_WORK_SUB/VieNeu-TTS/`. Không quét hay mở thư mục nào khác; chỉ xin quyền đúng thư mục này.
