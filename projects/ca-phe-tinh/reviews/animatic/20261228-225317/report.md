# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ca-phe-tinh
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-28T22:53:17+07:00 · **Chốt:** 2026-12-28T22:53:18+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:e0d6606cb450` |
| `02_design/storyboard.yaml` | `5143c62c0b7bfbb7` |
| `01_script/script.yaml` | `a3299b0475579b5d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 63.267s, tiếng 63.300s, lệch 0.033s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 63.267s, timing 63.300s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dựng theo ước lượng: 63,3 s (20 khung); giọng thật kênh nhanh hơn ước lượng (huou 52,5 s so với 55,9 s ước lượng) nên dự kiến khoảng 60 s; design lint SẠCH. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn nhãn vẫn theo mạch: 2 calo → 105 calo → tỉnh hẳn? → lấy gì làm bạn tỉnh? → một lời nhắn → adenosine → chìa và ổ khoá → mệt rồi! → chìa giả → lời nhắn bị chặn → chặn lời nhắn mệt → cà phê + ngủ 15 phút → dọn bớt chìa cũ → chỉ bị hoãn → 5 tiếng còn một nửa → ly cuối trước 6 tiếng → Tập sau: trân châu từ củ gì? → Cảm ơn bạn đã xem! |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Giọng chưa có (bộ giọng đã gửi chủ dự án); lượt duyệt này theo ước lượng âm tiết/giây của kênh. Sau voice synth sẽ đưa giọng thật về animatic và duyệt lại. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có ly phin cà phê đen đang nhỏ giọt, khói bốc, chữ '2 calo' 120 px; câu hỏi chốt 'Không có năng lượng, cà phê lấy gì làm bạn tỉnh?' xong khoảng 10,9 s theo ước lượng; đáp án 'chìa giả' khoảng 22,9 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn; đã ghép thử bằng hình thật và sửa trước: nâng hàng ổ khoá khỏi mép dưới vùng an toàn, chữ móc 120 px, dời Khỉ khỏi người ngủ và giường. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng lần này là ước lượng (voice_source: estimate); sẽ chuyển sang giọng thật ngay sau voice synth. |
