---
name: vp-qc-tong
description: Dùng khi cần QC tổng (10_final) cho video trong repo này — lấy bản mix đã duyệt làm master, dựng hồ sơ QC (tờ khung, tờ cỡ điện thoại, hoạt động hình, so phụ đề với kịch bản), chấm bảng điểm 5 tiêu chí trước khi đóng gói.
---

# QC tổng (10_final)

Nhìn như người xem, đo như kỹ thuật viên. Không chấm cảm tính: mọi mục phán đoán phải dẫn tới một tờ trong hồ sơ QC hoặc một số đo.
Thiết kế: `docs/superpowers/specs/2026-11-29-tool-qc-tong-design.md`.

1. `python -m vp gate projects/<dự án> mix` phải báo MỞ.
2. `python -m vp final build projects/<dự án>` (khoảng 20 giây):
   - master = `09_mix/video.mp4` chép nguyên byte, cùng phụ đề;
   - `10_final/qc/`:
     - `contact.png`: mỗi 2 giây một ảnh;
     - `mobile.png`: khung giữa mọi khung hình có chữ, rộng 400 px;
     - `activity.png` / `.json`: thay đổi hình theo thời gian, ngưỡng 0,002, có các mốc lời mới;
     - `script_diff.md`: phụ đề so với kịch bản theo từng đoạn;
     - `qc_manifest.json`.
3. `python -m vp final lint projects/<dự án>` phải báo SẠCH (A01–A10). Mix lại thì phải `final build` lại (A07, A10).
4. **Mở từng tờ ra xem bằng mắt:**
   - `contact.png`: xem như người xem lướt. Có chỗ nào gây lạc, khung nào trống hay rối?
   - `mobile.png`: chữ đọc được ở 400 px không? Chú ý cả chữ vẽ sẵn trong hình, không chỉ phần tử chữ.
   - `activity.png`: nền vàng là đoạn tĩnh 4–8 giây, nền đỏ là > 8 giây.
   - Khung cuối có nhãn AI của kênh (nếu `brand.ai_disclosure`).
5. **Bảng điểm FIN-C06:** 5 tiêu chí × 20 (Nội dung, Hình ảnh, Âm thanh, Nhịp độ, Hoàn thiện).
   - Mỗi tiêu chí ghi lý do bằng số đo hoặc mốc giây. Ghi 3 việc nên cải thiện nhất.
   - Chấm thật, không làm tròn lên cho lọt 85.
6. **Gửi master cho chủ dự án xem lần cuối trên điện thoại:**
   - chép qua file đã gửi (`fileUuid`), so mã băm luồng;
   - chỉ ghi vào `~/Documents/DEV_WORK_SUB/VieNeu-TTS/`.
7. Duyệt bằng `vp-kiem-duyet`, công đoạn `final`. Phần nhãn AI trong mô tả và khai báo khi tải lên kiểm ở cổng `package` (Tool 11).
