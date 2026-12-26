# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** luot-shorts-reels
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-27T00:00:52+07:00 · **Chốt:** 2026-12-27T00:01:04+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:159ecae44cee` |
| `09_mix/manifest.json` | `b22bdb07100c95cd` |
| `01_script/script.yaml` | `54de4045b8d020e4` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.2 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 67.067s, tiếng 67.066s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 15 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.4 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md khớp 15/15 đoạn giọng; 263 từ phụ đề = 263 từ kịch bản (bản Reels). |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem contact.png và mobile.png như người xem lần đầu: 1 video = 1 tiếng? (đồng hồ quay) → vì sao không dừng được? (hai hộp A/B) → mổ nút có hạt → chim A chắc chắn có hạt, nằm nghỉ → chim B lúc có lúc không, mổ mãi → hết hạt B vẫn mổ → vuốt = mổ nút → chán = không hạt → video hay ở đâu? → não thích điều bất ngờ, dopamine bùng lên → không có trang cuối → bạn = chim B → tự đặt điểm dừng → có lời nhắc thì lướt ít hơn → tập sau → kết. Một câu hỏi, một phép so sánh xuyên suốt, một mẹo; chỉ nhìn nhãn vẫn hiểu được ý chính (sửa theo góp ý chủ dự án 26/12/2026 'khó hiểu'). |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.png: đoạn tĩnh dài nhất 3,4 s (dưới 4 s). Lần dựng đầu có đoạn 11,9–15,9 s (4,0 s) ở cảnh chim A nằm nghỉ (chỉ thở 3 px) nên đã cho chim thở rõ hơn và mười chấm nhấp nháy; dựng lại 06→10. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png 400 px: mọi nhãn đọc được, nhãn loạt 48 px; chữ A, B, dấu hỏi trên hộp đọc được; nhãn hai thanh 'không nhắc', 'có lời nhắc' đọc được; hình thu nhỏ (mèo, bóng, bát, sao, mặt buồn) nhận ra. Tiếng −14,0 LUFS, đỉnh −2,2 dBFS, LRA 2,1 LU; SFX thấp hơn giọng ≥ 19 dB; giọng tempo 1,04. Chủ dự án nghe lại trên điện thoại. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Tổng 87/100. Nội dung 18/20: mở bằng trải nghiệm chung có 'Bạn' (2,5 s), câu hỏi và lời hứa trước 7 s, một phép so sánh A/B xuyên suốt, câu 'Tóm lại' trả lời thẳng câu hỏi, mẹo có bằng chứng (Lyngs 2020); 7 nguồn; trừ 2 vì phần dopamine vẫn là ý phụ hơi trừu tượng. Hình ảnh 17/20: mọi khung tràn mép (0% khung hai cạnh phẳng), khung đầu nói được ý khi tắt tiếng, hộp A/B nhận ra ngay, bàn tay theo số đo thật; trừ 3 vì phòng ngủ và hộp chim lặp nhiều khung, hai thanh so sánh khá tĩnh sau khi chạy ra. Âm thanh 17/20: 15 đoạn đủ âm tiết (0,89–1,06), ba câu chọn lại lượt; trừ 3 vì chưa nghe bằng tai 'đô pa min', 'ây ai'. Nhịp độ 17/20: 67,1 s (bản Reels), 18 khung, đổi khung trung bình 3,7 s, tĩnh dài nhất 3,4 s; trừ 3 vì dài hơn mục tiêu 12% và khung bảng tin 6,5 s. Hoàn thiện 18/20: phụ đề khớp 100% từ; trừ 2 vì vài cue ngắn đọc nhanh (cue 8 1,7 s). Ba việc cải thiện: (1) chủ dự án nghe 'dopamine' và 'AI'; (2) rút câu để về sát 60 s; (3) thêm không gian mới thay cho phòng ngủ lặp lại. |
