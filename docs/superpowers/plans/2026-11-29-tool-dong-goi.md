# Tool 11 — Đóng gói xuất bản: kế hoạch triển khai

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `python -m vp package init|build|lint` tạo gói `11_package/` (video, phụ đề, ảnh bìa dọc, chữ đăng cho 3 nền tảng, UPLOAD.md) và qua cổng `package` v2.

**Architecture:**
- `vp/package_tools.py`: nháp metadata, dựng gói, kiểm khung metadata.
- `vp/checks/package.py`: 7 mục tự động.
- Chữ đăng do Claude viết trong `metadata.yaml`; tool tự nối nhãn AI, nguồn, ghi công.

**Tech Stack:** Python 3, PyYAML, Pillow, numpy, ffmpeg, pytest.

**Spec:** `docs/superpowers/specs/2026-11-29-tool-dong-goi-design.md`

## Global Constraints
- **Giới hạn chữ:** tiêu đề YouTube ≤ 70 ký tự; mô tả YouTube ≤ 5000; chú thích TikTok ≤ 2200, Reels ≤ 2200 (tính sau khi nối phần tự động).
- **Nhãn AI trong chữ đăng:** `"{brand.ai_disclosure.text} (VieNeu-TTS)."` có mặt trong cả 3 file chữ khi kênh khai báo nhãn.
- **Thumbnail:** JPEG, đúng khung brief (1080×1920), < 2 MB, giống khung 0 của master (PSNR độ sáng ≥ 35 dB).
- **Nguồn:** mọi `script.sources[].url` có trong `youtube.txt`. TikTok/Reels ghi tên nguồn, không bắt buộc link.
- **Ghi công:** "Font Be Vietnam Pro (SIL Open Font License). Tiếng động và hình minh hoạ tự tạo."
- Thông báo tiếng Việt. Không tự dùng `review override`. Commit có attribution.

## Review Focus
1. Metadata còn `TODO` → build từ chối, nêu đúng khoá. *(Task 1 `test_build_rejects_todo`)*
2. Chữ đăng vượt giới hạn sau khi nối phần tự động → A03 trượt, nêu nền tảng. *(Task 2 `test_text_limits`)*
3. Thumbnail PNG gốc > 2 MB → JPEG giảm chất lượng tới khi < 2 MB. *(Task 1 `test_thumbnail_under_2mb`)*
4. Master đổi sau khi đóng gói → A07 trượt. *(Task 2 `test_package_current`)*
5. Kênh không khai báo nhãn AI → A04 đạt "không cần nhãn". *(Task 2 `test_ai_label_not_required`)*

---

### Task 1: `vp/package_tools.py` + CLI
**Produces:**
- `DIR = "11_package"`, `PackageError`
- `init(project) -> Path`: không ghi đè `metadata.yaml` đã có.
- `build(project, check_gate=True) -> Path`
- `texts(project, meta) -> dict[str, str]`: khoá `youtube`, `tiktok`, `reels`, mỗi giá trị là chữ đầy đủ.
- `lint(project)`

`metadata.yaml` (từ spec):
- các khoá chung: `language`, `made_for_kids`, `made_for_kids_reason`, `ai_disclosure`, `paid_promotion`;
- `youtube{title, description, hashtags, category}`;
- `tiktok{caption, hashtags}`;
- `reels{caption, hashtags}`.

Tests (`tests/test_package.py`):
- `test_init_draft_has_todo_and_defaults`: `made_for_kids` false theo audience, `ai_disclosure` true, `paid_promotion` false;
- `test_build_rejects_todo`;
- `test_build_outputs`: đủ file; video và srt trùng byte; `youtube.txt` có tiêu đề, nhãn AI, 3 link nguồn, ghi công; hashtag ở cuối;
- `test_thumbnail_under_2mb`;
- `test_gate_required`.

### Task 2: Check PKG-A01..A07 + checklist package v2
Các check:
- `package_files`
- `package_metadata`
- `package_text_limits`
- `package_ai_label`
- `package_thumbnail`
- `package_sources`
- `package_current`

Tests (`tests/test_package_checks.py`): mỗi check 1 ca đạt + 1 ca trượt; `test_package_checklist_v2`.

### Task 3: Skill `vp-dong-goi`, README, CLAUDE.md; gói dự án mẫu
- Viết `metadata.yaml` cho video mẫu.
- `build` → `lint` phải SẠCH.
- Duyệt cổng `package` lần đầu.
- Chép gói sang máy chủ dự án (chỉ thư mục VieNeu-TTS).
- Review độc lập cuối nhánh.
