# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** ai-doan-chu-reels
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-27T00:59:58+07:00 · **Chốt:** 2026-12-27T01:00:08+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:5ac9702dc1dc` |
| `09_mix/manifest.json` | `644097eb57ab982d` |
| `01_script/script.yaml` | `40c5179c5984ad68` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.3 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 61.800s, tiếng 61.800s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 14 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.5 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md khớp 14/14 đoạn giọng; 243 từ phụ đề = 243 từ kịch bản (bản Reels). |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem contact.png và mobile.png như người xem lần đầu: chúc mừng… sinh nhật? (bàn phím gợi ý) → AI cũng đang đoán? (màn trò chuyện chữ chạy) → chữ dễ xảy ra nhất (ba gợi ý) → kho chữ khổng lồ → đoán từng mảnh (toa dấu hỏi nối vào) → mảnh chữ (thẻ bị cắt) → hàng trăm lần đoán (tàu dài) → chấm điểm, chọn 1 → hỏi 2 lần, 2 câu khác (xúc xắc) → sai mà rất chắc chắn → giống bàn phím, to hơn → kiểm lại điều quan trọng → tập sau → kết. Một câu hỏi, một phép so sánh xuyên suốt (bàn phím ↔ chatbot), một việc làm được; chỉ nhìn nhãn vẫn hiểu ý chính. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.png: đoạn tĩnh dài nhất 3,5 s (dưới 4 s). Lần dựng đầu có đoạn 3,3–7,5 s (4,2 s) ở màn trò chuyện nên đã cho chữ câu trả lời trôi lên liên tục; trước đó render đo đứng hình 4,9 s ở cảnh so sánh nên đã thêm dòng chữ hiện dần; dựng lại 06→10. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png 400 px: mọi nhãn đọc được, nhãn loạt 48 px; bốn thẻ chữ gợi ý ('chúc mừng', 'sinh nhật', 'năm mới', 'bạn') đọc được; ô gợi ý vàng, toa dấu hỏi, chữ gạch đỏ nhận ra. Tiếng −14,0 LUFS, đỉnh −2,3 dBFS, LRA 2,1 LU; SFX thấp hơn giọng ≥ 20 dB; giọng tempo 1,04. Mép khung: 0% khung có hai cạnh đối diện phẳng. Chủ dự án nghe lại trên điện thoại. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Tổng 87/100. Nội dung 18/20: mở bằng trải nghiệm ai cũng có (bàn phím gợi ý 'sinh nhật', 2,8 s), câu hỏi trước 7 s, một phép so sánh xuyên suốt, câu 'Tóm lại' khép lại so sánh, việc làm được cuối bài; 6 nguồn gốc; trừ 2 vì ý 'mảnh chữ' vẫn hơi trừu tượng khi chưa có ví dụ chữ thật bị cắt. Hình ảnh 17/20: mọi khung tràn mép (0% hai cạnh phẳng sau khi thêm kệ sách và đồ vật), khung đầu nói được ý khi tắt tiếng, đoàn tàu mảnh chữ dễ nhớ; trừ 3 vì phòng ngủ/bàn học lặp lại và chữ trên màn hình chỉ là vạch giả. Âm thanh 17/20: 14 đoạn đủ âm tiết (0,88–1,06), bốn câu chọn lại lượt; trừ 3 vì chưa nghe bằng tai 'ây ai', 'chát bót'. Nhịp độ 18/20: 61,8 s (bản Reels), 15 khung, đổi khung trung bình 4,1 s, tĩnh dài nhất 3,5 s; trừ 2 vì vài khung sơ đồ dài 5 s. Hoàn thiện 17/20: phụ đề khớp 100% từ; trừ 3 vì cảnh 'kiểm lại' có hai hàng kệ sách hơi rối quanh nhãn. Ba việc cải thiện: (1) chủ dự án nghe 'AI' và 'chatbot'; (2) thêm ví dụ chữ thật bị cắt thành mảnh; (3) đa dạng không gian thay cho bàn học lặp lại. |
