# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ngon-tay-nhan
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-08T11:50:23+07:00 · **Chốt:** 2026-12-08T11:50:24+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:01d7b51203e0` |
| `02_design/storyboard.yaml` | `370a7b752e0ae2b5` |
| `01_script/script.yaml` | `23a0e93ad3698934` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 33.600s, tiếng 33.600s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 33.600s, timing 33.633s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 33,6 s dựng với giọng thật (scratch = 11 đoạn vieneu-mac), 15 khung. Hình khớp câu đang đọc: 0 s bạn nhỏ trong bồn + chữ móc; khung hai bàn tay khi nói 'đứt dây thần kinh'; 'da ngấm nước phồng lên?' khi nói giả thuyết sai; mặt cắt mạch máu khi nói 'thần kinh ra lệnh'; ngâm tay khi nói phép thử bác sĩ; nhặt bi khi nói thí nghiệm; hai bảng khi nói nghiên cứu khác; câu hỏi bình luận; mây 100 voi; màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: ngón nhăn không phải vì nước → đứt thần kinh thì không nhăn → không phải da phồng → thần kinh co mạch máu → thịt xẹp da nhăn → bác sĩ dùng để thử → giả thuyết bám đồ ướt → còn tranh luận → hỏi bình luận → tập sau → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã có giọng thật: voice_source = scratch (11 đoạn vieneu-mac, 3 lượt mỗi câu). Nhịp: câu móc 1,9 s; câu dài nhất S03-02 4,2 s; ngừng sau dấu câu 0,04–0,54 s; không đoạn nào bị cắt chữ (mép đầu/cuối ≥ 30 dB dưới mức đoạn). |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là bạn nhỏ trong bồn vẫy bàn tay nhăn, chữ móc + nhãn loạt hiện sẵn; lời móc vào từ 0 s, dài 1,9 s; đổi khung ở khoảng 1,0 s, 1,9 s và 3,7 s; câu 2 nâng cấp bằng bằng chứng đứt dây thần kinh. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 4 cảnh đúng kịch bản đã duyệt; asset vẽ thật, bàn tay và sơ đồ đã làm mềm theo góp ý chủ dự án; design ĐẠT. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 33,6 s; timeline thêm nhịp thở (0,4 s giữa câu, 0,8 s giữa cảnh) và đuôi 1 s sẽ về khoảng 38–39 s, đúng mục tiêu 38 s. design lint SẠCH với tốc độ đọc thật. |
