# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** sao-bien
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-17T19:46:23+07:00 · **Chốt:** 2026-12-17T19:46:24+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:94e5bfe36f95` |
| `02_design/storyboard.yaml` | `294cd710ecaa9761` |
| `01_script/script.yaml` | `d19461ca1f086515` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 64.867s, tiếng 64.900s, lệch 0.033s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 64.867s, timing 64.900s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Animatic 64,9 s theo ước tính: đoạn 2,5–4,9 s, đổi khung đều, câu trả lời đầu (kéo co) ở ~10 s, câu móc giữa video ở ~31 s; không đoạn dồn. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Tắt tiếng chỉ xem hình: sao biển ôm vẹm → không răng → vỏ khoá → kéo co → chân ống bám → khe hé → lộn dạ dày → tràn qua khe → tan → thu về → mười vỏ rỗng; mạch đọc được nhờ chữ từ khoá. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nghe: lời tự đủ nghĩa, mỗi bước có chủ ngữ rõ (sao biển, chân ống, cơ vẹm, dạ dày); không câu nào cần nhìn hình mới hiểu. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 đang chuyển động (dạ dày phập phồng, máy phóng), chữ 'ăn bằng dạ dày lộn ra ngoài' + câu móc ngay giây 0; đổi khung lúc ~3,3 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: hình đã vẽ thật và ghép thử theo box; chỉ chờ giọng thật để khoá nhịp. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng là ước tính 4,58 âm tiết/s của kênh; rủi ro giọng thật nhanh hơn đã biết, sẽ dựng lại bằng giọng thật (voice to-animatic) và duyệt lại. |
