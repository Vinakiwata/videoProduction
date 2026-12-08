# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ngon-tay-nhan
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-08T10:53:41+07:00 · **Chốt:** 2026-12-08T10:53:43+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:d2deddcde90c` |
| `02_design/storyboard.yaml` | `ff12de1c836e0ea8` |
| `01_script/script.yaml` | `beb6874fefcc07b7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 34.800s, tiếng 34.800s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 34.800s, timing 34.800s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 34,8 s (nguồn lời: ước tính theo âm tiết, 4,58 âm tiết/giây) qua tờ khung mỗi 2 s (/tmp/nt/atc.png), 15 khung. Hình khớp câu đang đọc: 0 s bạn nhỏ trong bồn + chữ móc; 2 s hai bàn tay 'đứt dây thần kinh'; 6 s 'da ngấm nước phồng lên?'; 10 s mặt cắt mạch máu; 12 s thịt xẹp; 16 s phép thử bác sĩ; 18–22 s kẹp bi/lốp; 24 s hai nghiên cứu; 26 s câu hỏi bình luận; 30 s mây 100 voi; 32 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: ngón nhăn không phải vì nước → đứt thần kinh thì không nhăn → không phải da phồng → thần kinh co mạch máu → thịt xẹp da nhăn → bác sĩ dùng để thử → giả thuyết bám đồ ướt → còn tranh luận → hỏi bình luận → tập sau → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng 11 đoạn sẽ gửi chủ dự án — điểm dừng 1). Chỉ nghe nhịp sau khi có giọng. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là bạn nhỏ trong bồn vẫy bàn tay nhăn, chữ móc + nhãn loạt hiện sẵn; lời 'Ngón tay nhăn khi tắm không phải vì ngấm nước.' vào từ 0 s cùng whoosh; đổi khung ở 1,1 s và 2,2 s; câu 2 nâng cấp bằng bằng chứng đứt dây thần kinh. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 4 cảnh đúng kịch bản đã duyệt; asset vẽ thật, bàn tay và sơ đồ đã làm mềm theo góp ý chủ dự án; design ĐẠT. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (34,8 s; timeline thêm nhịp thở sẽ về khoảng 38–40 s, đúng mục tiêu 38 s). Timeline chưa khoá: dựng lại sau khi có giọng thật. |
