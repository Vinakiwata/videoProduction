# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** hong-hac
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-16T21:07:57+07:00 · **Chốt:** 2026-12-16T21:07:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:e7d23fd61e4b` |
| `04_voice/voice_manifest.yaml` | `4f5e2a4f8e55cdcb` |
| `02_design/storyboard.yaml` | `caafac49961d37f1` |
| `01_script/script.yaml` | `3b570b7f7c5df69a` |
| `00_brief/brief.yaml` | `3eda36ba9a7b2f93` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 25 đoạn, 25 khung, 37 cue, 6 SFX; tổng 2887 khung = 96.233s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 30 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với giọng thật (2887 khung = 96,2 s @30 fps, 25 khung hình, 37 cue). Không cue nào vào muộn quá 0,5 s so với từ khoá: 0 s khung 0 mớm sữa đỏ + whoosh, lời ngay khung 0; 2,5 s chim con lấm đỏ + pop; 6,0 s bố mẹ phai; 10,6 s câu hỏi 'hồng từ đâu ra?' (pop Khỉ 11,3 s); 14,4 s cà rốt (lời hứa); 17,6 s không tự làm màu (câu trả lời đầu tiên); 21,6 s sắc tố cà rốt; 24,7 s chuỗi tảo–tôm–lông; 29,6 s vườn thú; 33,3 s hai chim; 37,8 s hai mỏ; 40,9 s mớm cận; 44,2 s màu chảy sang con + pop; 48,4 s thanh thời gian; 53,4 s 'biết trang điểm!' (pop Khỉ 53,9 s); 56,1 s tuyến dầu; 60,6 s cọ lông; 64,0 s thước đo; 70,2 s cà rốt ở người; 73,5 s bàn tay; 77,8 s mắt vẫn trắng; 83,5 s trao màu; 88,0–89,0 s khoảng ngắt 1 s; 89,0 s bọ Namib; 93,1 s màn kết, click 93,7 s. Phụ đề khớp lời (cue 6 xuống dòng giữa 'cà / rốt' do tự ngắt theo độ dài — ghi nhận, không sai chữ). |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo luật 16/12: breath 0,35 s giữa đoạn, 1,1 s khi chuyển vấn đề (6 lần), đuôi 1,0 s. Câu hỏi chính 10,6 s, lời hứa 14,4 s, câu trả lời đầu tiên 17,6 s (trước giây 20); câu móc giữa video 53,4 s; góc con người 70,2 s; ngắt 1 s trước câu nối. Tổng 96,2 s, vượt khung 75–90 s 6 s do nhịp nghỉ dài hơn — giữ để giọng ngắt quãng rõ, báo chủ dự án. |
