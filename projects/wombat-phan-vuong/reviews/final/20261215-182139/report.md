# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** wombat-phan-vuong
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-15T18:21:39+07:00 · **Chốt:** 2026-12-15T18:21:49+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:16b949204d48` |
| `09_mix/manifest.json` | `17c3107553ba9993` |
| `01_script/script.yaml` | `9a38f5b80c9da8fe` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.4 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 51.467s, tiếng 51.466s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 13 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.3 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 13/13 đoạn giọng; phụ đề master trùng từng chữ với script.yaml (211/211 từ). Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (14 khung hình + khung cuối). Mạch đi một chiều: móc hai sự thật lạ (0–7 s) → câu hỏi chính 'góc vuông?' 7 s → loại hai giả thuyết (10–16 s) → hai manh mối ruột cuối, chỗ cứng chỗ mềm (16–28 s) → ví dụ túi đất nặn que kem (28–35 s) → ruột nặn khối vuông (35–40 s) → lợi ích không lăn đi (40–45 s) → ngắt 1 s → teaser cá heo → theo dõi. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 2,3 s (32,0–34,3 s túi vuông; 49,2–51,4 s đuôi màn kết), không đoạn nào ≥ 4 s. freezedetect 3 s trên bản render: không có. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('phân khối vuông!', 'cả trăm viên!', 'góc vuông?', 'lỗ vuông? không!', 'xương? không!', 'đoạn ruột cuối', 'chỗ cứng, chỗ mềm!', 'túi có que kem', 'mặt phẳng, cạnh cứng', 'nặn thành khối vuông!', 'không lăn đi!', 'cá heo!', 'Cảm ơn bạn đã xem!', 'THEO DÕI'); nhãn loạt 'Động vật kỳ lạ #13' đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: kênh bỏ nhãn AI trên video từ 08/12/2026 theo quyết định chủ dự án (không còn brand.ai_disclosure, DSN-A12 tự bỏ qua); khung cuối 51,4 s trong mobile.png không có nhãn, đúng quyết định. Chủ dự án tự gắn nhãn AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 89/100.<br>- Nội dung 19/20: hai sự thật lạ ở móc, loại hai giả thuyết sai, hai manh mối từ nghiên cứu bình duyệt (Yang 2021 Soft Matter) và 3 nguồn báo khoa học; lời giải bằng ví dụ túi đất nặn que kem dễ hiểu; câu cuối vòng về khối vuông. Trừ 1: chưa nói vì sao phân khô (ruột hút nước) — cắt để giữ nhịp.<br>- Hình ảnh 17/20: khung 0 tương phản mạnh, wombat đúng bản duyệt, sơ đồ rõ. Trừ 3: sơ đồ ruột còn giản lược, mặt cắt ruột (35 s) hơi trừu tượng; X-quang xương mờ.<br>- Âm thanh 18/20: −14,0 LUFS, đỉnh −1,4 dBFS; giọng 4,55 âm tiết/giây theo nhịp chậm đã chốt, chọn lượt nhấn nhá nhất; SFX thấp hơn giọng ≥ 7,9 dB. Trừ 2: hai đoạn có gợn nhỏ −44 dBFS ở 20 ms cuối; chủ dự án chưa nghe xác nhận độ nhấn nhá.<br>- Nhịp độ 18/20: câu hỏi chính 7 s, đổi hình 2–5 s, không đoạn tĩnh ≥ 2,3 s, ngắt 1 s trước teaser. Trừ 2: S03-01 dài 6,8 s một khung.<br>- Hoàn thiện 17/20: phụ đề khớp 100%, nhãn loạt, màn kết. Trừ 3: teaser cá heo hình đơn giản.<br>3 việc cải thiện: (1) cảnh mặt cắt có hình cơ thể con vật làm khung tham chiếu; (2) tách khung >6 s thành hai; (3) teaser có chi tiết hé lộ hấp dẫn hơn. |
