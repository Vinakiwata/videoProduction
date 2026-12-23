---
name: vp-dong-goi
description: Dùng khi cần đóng gói xuất bản (11_package) cho video trong repo này — viết tiêu đề, mô tả, chú thích, hashtag cho YouTube Shorts / TikTok / Reels, xuất ảnh bìa dọc, phụ đề, hướng dẫn tải lên, kèm nhãn AI và nguồn.
---

# Đóng gói xuất bản (11_package)

Gói phải đủ để chủ dự án tải lên mà không phải nghĩ thêm. Chữ đăng do người viết; tool nối nhãn AI, nguồn, ghi công và kiểm giới hạn.
Thiết kế: `docs/superpowers/specs/2026-11-29-tool-dong-goi-design.md`.

1. `python -m vp gate projects/<dự án> final` phải báo MỞ.
2. `python -m vp package init projects/<dự án>` tạo `11_package/metadata.yaml` nháp.
   - Điền sẵn: dành cho trẻ em theo `brief.audience`, khai báo AI theo `brand.ai_disclosure`, quảng cáo theo `brief.is_advertising`.
   - Lệnh này không ghi đè bản đã sửa.
3. **Viết chữ đăng** (thay mọi `TODO`):
   - **Tiêu đề YouTube ≤ 70 ký tự:** câu khẳng định bất ngờ mà video chứng minh (sự thật lạ về "bạn", hoặc con số lớn + nghịch lý), có từ khoá người ta sẽ gõ tìm. Trùng chữ móc của ảnh bìa và câu đầu. Không mở đầu bằng "Vì sao" (số liệu kênh: 34,5% so với 46,7%, xem `channels/khi-kham-pha/analytics.yaml`). Không hứa điều video không có.
   - **Mô tả YouTube (góp ý tối ưu 23/12/2026): 2–3 dòng**, chứa từ khoá người ta gõ tìm (cả câu hỏi gốc "vì sao…"), không chèn link. Tool tự thêm một dòng "Nguồn tham khảo: <tên tổ chức>" và ghi link đầy đủ vào `nguon_tham_khao.txt` (không đăng).
   - **Bình luận ghim:** `youtube.pinned_comment` là một câu hỏi mở gắn với đời sống người xem (ví dụ "Nhà bạn chỗ nào Wi-Fi yếu nhất?"); chủ dự án tự bình luận và ghim sau khi đăng.
   - **Chú thích TikTok/Reels:** 1–2 câu ngắn, móc tò mò, có emoji vừa phải. Gợi ý "xem hết" chỉ khi câu trả lời thật sự ở cuối.
   - **Hashtag (luật 15/12/2026):** đúng 5 thẻ mỗi nền tảng, thứ tự từ cụ thể tới rộng, vì YouTube chỉ hiện 3 thẻ đầu trên tiêu đề:
     1. tên con vật/hiện tượng mà người xem gõ tìm (`#wombat`, `#caheo`, `#gaubaccuc`);
     2. chủ đề rộng tiếng Việt không dấu, có lượng tìm lớn: `#dongvat`, `#khoahoc`, `#kienthuc`;
     3. YouTube: `#shorts` để cuối. TikTok: thêm `#hoccungtiktok`, `#learnontiktok` (cộng đồng học tập của TikTok Việt Nam). Reels: thêm `#khikhampha`.
     Không dùng thẻ tự đặt không ai tìm (`#dongvatkyla`), không `#fyp`/`#xuhuong`/`#viral`. Từ khoá quan trọng hơn thẻ: chú thích TikTok/Reels phải chứa tên con vật cả tiếng Anh lẫn tiếng Việt và cụm người ta gõ tìm (vd. "phân hình khối vuông").
   - Không tự viết nhãn AI, nguồn hay ghi công: tool tự nối (ghi công nằm ở `nguon_tham_khao.txt`).
3b. **Phụ đề dịch (khi chủ dự án cần, ví dụ tiếng Anh):** viết `11_package/subtitles.<mã>.srt` (vd. `en`). Dịch từng cue theo nghĩa lời đọc; chép nguyên số cue và mốc thời gian từ `10_final/subtitles.srt`; mỗi dòng ≤ 48 ký tự, tối đa 2 dòng. `package build` kiểm: lệch mốc, thiếu cue hay cue trống thì dừng. File đạt sẽ được đưa vào manifest, UPLOAD.md và zip của `vp xuat`.
4. `python -m vp package build projects/<dự án>`:
   - chép video và phụ đề từ `10_final`;
   - xuất `thumbnail.jpg` (khung ảnh bìa, < 2 MB);
   - ghi `youtube.txt`, `tiktok.txt`, `reels.txt`, `UPLOAD.md`, `package_manifest.json`.
5. `python -m vp package lint projects/<dự án>` phải báo SẠCH (A01–A07). Sửa `metadata.yaml` hay dựng lại master thì phải build lại (A07).
6. **Đọc lại cả 3 file chữ như người xem:**
   - đúng nội dung video không;
   - có câu nào lặp, sai chính tả;
   - nguồn rút gọn có trùng tên không.
   Thu ảnh bìa về 108×192: chữ chính vẫn đọc được.
7. **Duyệt bằng `vp-kiem-duyet`, công đoạn `package`.**
8. **Giao gói cho chủ dự án:**
   - chép cả thư mục `11_package` (trừ `package_manifest.json`) qua file đã gửi (`fileUuid`);
   - chỉ ghi vào `~/Documents/DEV_WORK_SUB/VieNeu-TTS/`;
   - so mã băm.
   Không tự tải lên nền tảng: đăng bài là hành động công khai, cần chủ dự án tự làm hoặc cho phép từng lần.
9. **Xuất vào thư mục sản phẩm:** `python -m vp xuat projects/<dự án>` (cần cổng `package` mở, gói khớp bản hiện tại) → `san_pham/<dự án>/` (zip gói đăng, ảnh bìa, info.json) và mục lục `san_pham/README.md`. Zip dựng tất định: xuất lại không đổi byte nếu nội dung không đổi.
