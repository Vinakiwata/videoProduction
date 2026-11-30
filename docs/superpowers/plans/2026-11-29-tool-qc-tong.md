# Tool 10 — QC tổng + nhãn AI: kế hoạch triển khai

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:**
- Nhãn "Giọng đọc tạo bằng AI" bắt buộc ở màn kết (DSN-A12).
- `python -m vp final build|lint` chép master từ 09 và dựng hồ sơ QC, cổng `final` v3.

**Architecture:**
- `brand.ai_disclosure` nằm trong hồ sơ kênh và được chép sang brief như mọi khoá brand. Check design mới đọc từ brief, giống `storyboard_mascot`.
- `vp/final_tools.py` lo chép master, dựng tờ ảnh (Pillow + ffmpeg), đo hoạt động hình (numpy trên khung thu nhỏ) và so kịch bản.
- `vp/checks/final.py` chứa các check mới.

**Tech Stack:** Python 3, numpy, Pillow, ffmpeg, PyYAML, pytest.

**Spec:** `docs/superpowers/specs/2026-11-29-tool-qc-tong-design.md`

## Global Constraints
- Nhãn: `brand.ai_disclosure = {text: "Giọng đọc tạo bằng AI", font_px: 48, where: end_card}`. Kênh không dùng giọng AI thì bỏ khoá này; khi đó DSN-A12 đạt với ghi chú "kênh không khai báo".
- DSN-A12 (chặn):
  - khung hình cuối có phần tử chữ mà `text` trùng y `ai_disclosure.text` (so sau khi gộp khoảng trắng);
  - `font_px ≥ ai_disclosure.font_px`;
  - box nằm trong vùng an toàn (dùng `vp.platforms.safe_margins(brief)`);
  - ước thời gian hiển thị ≥ 2 giây: (1 − enter.at) × est_duration_s của đoạn ≥ 2.
- Master chép byte. Bản tờ điện thoại rộng 400 px.
- FIN-A09: đoạn tĩnh = không có cặp khung cách 0,1 giây nào thay đổi quá ngưỡng **và** không có đoạn giọng nào bắt đầu trong đoạn đó. Fail khi > 8 giây.
- Thông báo cho người dùng bằng tiếng Việt. Không tự dùng `review override`.
- Commit kết thúc bằng hai dòng attribution của phiên.

## Review Focus
1. Video có đoạn tĩnh dài nhưng có lời mới bắt đầu ở giữa → không bị tính là đoạn chết. *(Task 3 `test_dead_segment_broken_by_voice`)*
2. Phụ đề thiếu một câu, hay đổi một chữ trong một câu → script_diff nêu đúng đoạn. *(Task 3 `test_script_diff_reports_segment`)*
3. Kênh không có `ai_disclosure` → DSN-A12 đạt, không chặn kênh khác. *(Task 1 `test_ai_label_not_required`)*
4. Chạy `final build` lại sau khi mix lại → hồ sơ QC cũ bị thay; chạy hỏng thì không để `qc_manifest` cũ lọt FIN-A10. *(Task 3 `test_failed_build_clears_manifest`)*
5. Khung cuối có nhãn nhưng nhỏ hơn 48 px, hay nằm ngoài vùng an toàn → A12 trượt. *(Task 1 `test_ai_label_rules`)*

---

### Task 1: Nhãn AI — schema, DSN-A12, checklist design v7
**Files:**
- Modify: `vp/schemas/channel.schema.json`, `vp/schemas/brief.schema.json` (thêm `brand.ai_disclosure`), `vp/checks/design.py`, `checklists/design.yaml`, `channels/khi-kham-pha/channel.yaml`
- Test: `tests/test_ai_label.py`

**Produces:** check `storyboard_ai_label(project, params{path, brief, min_s: 2})`.

- [ ] Viết test (fixture storyboard 1080×1920, brief có `ai_disclosure`):
  - `test_ai_label_passes`;
  - `test_ai_label_rules` (thiếu chữ / 40 px / box ngoài vùng an toàn / enter.at quá muộn → fail, lý do nêu rõ);
  - `test_ai_label_not_required`;
  - `test_channel_has_ai_disclosure` (kênh khi-kham-pha load được, có text đúng);
  - `test_design_checklist_v7` (version 7, có DSN-A12, severity chan).
- [ ] Chạy `python3 -m pytest tests/test_ai_label.py -q`. Expected: FAIL.
- [ ] Cài đặt. Chạy lại. Expected: PASS. Chạy toàn bộ test. Expected: pass.
- [ ] Commit `feat(design): nhãn AI bắt buộc ở màn kết — DSN-A12, checklist design v7`.

### Task 2: Nhãn AI trên dự án mẫu, dựng lại 00→09
- [ ] Brief mẫu thêm `brand.ai_disclosure`.
- [ ] Storyboard S05-02-a:
  - e1 (nút) đổi y 62 → 60,5;
  - thêm e5 chữ label 48 px trắng `#FFFFFF`, box x 7 y 71 w 76 h 4,5, `enter fade at 0.1`.
- [ ] Dựng lại theo thứ tự brief → design preview/lint → animatic → (giọng không đổi) → timeline → animation → presentation → render → mix.
- [ ] Duyệt lại từng cổng, cập nhật bằng chứng có nhắc màn kết. Mở tờ khung xem bằng mắt.
- [ ] Commit nội dung.

### Task 3: `vp/final_tools.py` + CLI
**Produces:**
- `DIR = "10_final"`, `FinalError`
- `build(project, check_gate=True) -> Path`
- `activity(video: Path, step_s=0.1, width=160) -> list[float]`: điểm thay đổi trung bình |Δ|/255 cho từng bước
- `dead_segments(scores, step_s, threshold, voice_starts_s) -> list[tuple[float, float]]`
- `script_diff(project) -> list[dict]`: mỗi mục `{segment, status: ok|missing|extra|changed, script, subtitles}`
- `lint(project)`

`build` thực hiện theo thứ tự:
1. kiểm cổng `mix`;
2. xoá `qc_manifest.json` cũ;
3. chép master và srt;
4. dựng `contact.png`, `mobile.png`, `activity.json`/`.png`, `script_diff.md`;
5. ghi `qc_manifest.json`: `{master_sha256, mix_sha256, srt_sha256, longest_dead_s, dead_segments, threshold, script_diff_ok, loudness}`.

- [ ] Viết test `tests/test_final.py`. Video giả tạo bằng ffmpeg: 3 giây có `testsrc` chuyển động + 9 giây màu đứng yên.
  - `test_activity_detects_static`;
  - `test_dead_segment_broken_by_voice`;
  - `test_script_diff_reports_segment`;
  - `test_build_outputs` (đủ file, master trùng byte với 09, tờ điện thoại rộng 400 px);
  - `test_failed_build_clears_manifest`;
  - `test_gate_required`.
- [ ] Chạy. Expected: FAIL. Cài đặt + CLI. Chạy lại. Expected: PASS.
- [ ] Commit `feat(final): Tool 10 — master + hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản)`.

### Task 4: Check FIN-A07..A10 + checklist final v3
- `final_master_is_mix`, `final_script_match`, `final_no_dead_segment` (`max_s: 8`), `final_qc_current`.
- [ ] Test `tests/test_final_checks.py`: mỗi check 1 ca đạt, 1 ca trượt; checklist v3 load được, artifacts đúng spec.
- [ ] FAIL → cài đặt → PASS → toàn bộ test pass → commit.

### Task 5: Skill `vp-qc-tong`, README, CLAUDE.md; chạy dự án mẫu
- [ ] Skill theo khuôn `vp-mix`. Chạy `final build` + `final lint` (Expected: SẠCH). Mở các tờ ảnh xem bằng mắt. Commit.

Sau Task 5:
- Duyệt cổng `final` lần đầu bằng tay, chấm bảng điểm 5 tiêu chí.
- Review độc lập cả nhánh.
- Rồi sang Tool 11 (chủ dự án dặn chạy tiếp).
