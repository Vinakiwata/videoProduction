# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** huou-cao-co-7-dot-reels
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-27T22:21:37+07:00 · **Chốt:** 2026-12-27T22:21:38+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:6354b47a1ad8` |
| `02_design/storyboard.yaml` | `421e3faecd324069` |
| `01_script/script.yaml` | `974fc5ee7461badc` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 52.267s, tiếng 52.266s, lệch 0.001s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 52.267s, timing 52.271s, lệch 0.004s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dựng lại từ giọng thật: voice_full 52,3 s (bản Reels, câu cuối Khỉ Khám Phá), trung vị 4,92 âm tiết/giây; design lint vẫn SẠCH với độ dài thật (DSN-A07 đạt). |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Theo thứ tự khung chỉ nhìn nhãn vẫn theo được mạch: 7 đốt, bằng cổ bạn? → cổ dài nhờ đâu? → cổ bạn: 7 đốt nhỏ → 1 đốt dài như thước kẻ → không thêm đốt → gần như đều 7 → 1 gen, nhiều việc → số 7 bị khoá → đốt cổ thứ 8? → với xa thêm 50 phân → dạng chân uống nước → sờ đốt cổ thứ 7 → Tập sau: mèo kêu meo → kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã đo giọng thật: 14 đoạn, tỉ lệ đỉnh âm tiết/âm tiết kịch bản 0,89–1,00 (S01-01 18/18, S03-03 25/25, S03-02 17/19). Lần đầu S05-04 lệch 1,08 nên thử riêng 4 lượt (11/11/13/13 đỉnh trên 12): bỏ t3, t4 sang recordings_loai, còn 11/12 = 0,92; bản Reels dùng lượt S05-06_s1_t3 của kem-danh-rang-nuoc-cam cho câu Khỉ Khám Phá: 11/11 = 1,00. Mép đầu 0,02–0,08 s. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có hươu cao cổ cả thân, 7 đốt cổ sáng, chữ '7 đốt, bằng cổ bạn?', nhãn loạt, Khỉ thắc mắc; câu đầu so với 'cổ bạn'; câu hỏi S01-02 xong ở khoảng 7,6 s (S01-01 4,04 s + nghỉ + 3,56 s). |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn trước khi dựng hoạt ảnh: nhịp thật 52,5 s ngắn hơn ước lượng 55,9 s, mọi nhãn vẫn đủ thời gian đọc (design lint SẠCH). |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng là giọng thật (to-animatic, manifest 'scratch'); tổng 52,3 s so với ước lượng 55,9 s. |
