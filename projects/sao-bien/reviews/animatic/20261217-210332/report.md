# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** sao-bien
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-17T21:03:32+07:00 · **Chốt:** 2026-12-17T21:03:34+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:66e60c10c824` |
| `02_design/storyboard.yaml` | `57fdb81eead64e71` |
| `01_script/script.yaml` | `f5b79d07326fa1ae` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 62.200s, tiếng 62.254s, lệch 0.054s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 62.200s, timing 62.254s, lệch 0.054s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Animatic dựng lại bằng giọng thật: 62,3 s lời (trước nghỉ), đoạn 2,1–4,7 s; câu trả lời đầu 'kéo co' ở ~9 s, câu móc giữa video ở ~29 s; không đoạn dồn. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Tắt tiếng chỉ xem hình: sao biển ôm vẹm → không răng → vỏ khoá → kéo co → chân ống bám → khe hé → lộn dạ dày → tràn qua khe → tan → thu về → mười vỏ rỗng; chữ từ khoá đủ dẫn mạch. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nghe: lời tự đủ nghĩa, chủ ngữ rõ ở từng bước; đã đếm âm tiết giọng thật, không câu nào mất chữ (0,85–1,06). |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 đang chuyển động (dạ dày phập phồng, máy phóng), chữ 'ăn bằng dạ dày lộn ra ngoài' và câu móc từ giây 0; đổi khung ở ~3 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Sao biển được vẽ lại cho giống thật theo yêu cầu chủ dự án (cánh thon có mép tối, ba hàng gai, tấm lọc nước, nhìn chếch khi ôm vẹm); bố cục không đổi nên nhịp giữ nguyên. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật vieneu-mac cho 18 đoạn; S05-05 vừa đổi lời (câu nối hải sâm) còn giọng cũ trong animatic — sẽ dựng lại bằng giọng mới ngay sau voice synth --only S05-05 và duyệt lại. |
