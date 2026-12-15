# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ot-cay-ao-giac
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-15T21:30:55+07:00 · **Chốt:** 2026-12-15T21:30:56+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:41ebf53b5020` |
| `02_design/storyboard.yaml` | `33e61ce21e2330f8` |
| `01_script/script.yaml` | `157ed4e9eea00c50` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 67.400s, tiếng 67.400s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 67.400s, timing 67.400s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 67,4 s (nguồn lời: ước tính theo âm tiết) qua tờ khung mỗi 5 s (/tmp/ot_am.png, 2–62 s), đối chiếu phụ đề: 2 s khung 0 'ớt không hề nóng' đúng câu móc; 7 s 'lừa não?' + Khỉ thắc mắc đúng câu hỏi chính; 12 s 'chìa khoá giả' đúng câu chất cay bấm công tắc; 17 s Nobel; 22–27 s chuột hay chim, chuột né chim ăn; 32 s vị cay là vũ khí; 37 s địa cầu hơn 2 tỷ người; 42–47 s tàu lượn; 52 s nước không ăn thua; 57 s lửa ảo; 62 s teaser tỏi. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: ớt không nóng → chim không thấy cay → lừa não? → công tắc báo nóng → chìa khoá giả → Nobel → chuột hay chim → chuột né, chim ăn → chim gieo hạt → vị cay là vũ khí → 2 tỷ người → tưởng nguy mà an toàn → mê cái bẫy → nước không ăn thua → uống sữa → lửa ảo → vũ khí giấu kín → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: nguồn lời = estimate (bộ giọng 18 đoạn gửi chủ dự án — điểm dừng 1). Chỉ nghe kịch bản vẫn hiểu chuỗi 4 tầng nối nhân quả, mỗi tầng trả lời câu hỏi tầng trước; Nobel đọc 'Nô ben', Rozin đọc 'Rô din'. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: khung 0 tương phản (ớt đỏ, lửa cam vàng, nền xanh đêm), chữ 80 px, nhãn loạt, whoosh nhẹ, lời ngay khung 0 bằng khẳng định lạ nhắc 'bạn' (không 'Vì sao', không bảo người xem làm gì); 3,3 s điều lạ thứ hai về chim. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch đúng dàn ý chủ dự án duyệt 15/12; mọi asset đã vẽ thật và ghép đúng ô. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (67,4 s ở 4,58 âm tiết/giây, nhịp chậm đã chốt). design lint SẠCH. Timeline khoá sau khi có giọng thật. |
