# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** luot-shorts-reels
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-26T23:54:38+07:00 · **Chốt:** 2026-12-26T23:54:39+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:4182320bfaef` |
| `02_design/storyboard.yaml` | `fe4e121368de57a6` |
| `01_script/script.yaml` | `54de4045b8d020e4` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 59.467s, tiếng 59.456s, lệch 0.011s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 59.467s, timing 59.492s, lệch 0.025s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dựng lại từ giọng thật: voice_full 59,5 s, trung vị 4,5 âm tiết/giây; design lint vẫn SẠCH với độ dài thật (DSN-A07 đạt); đoạn dài nhất S03-03 (6,2 s) đã chia hai khung não im / não sáng. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Theo thứ tự khung chỉ nhìn nhãn vẫn theo được mạch: 1 video = 1 tiếng? → vì sao không dừng được? → mổ nút, có hạt → chim A: chắc chắn có hạt → chim B: lúc có lúc không → hết hạt: B vẫn mổ → vuốt = mổ nút → chán = không hạt → video hay ở đâu? → thích điều bất ngờ → dopamine bùng lên → không có trang cuối → bạn = chim B → tự đặt điểm dừng → lướt ít hơn → Tập sau → kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã đo giọng thật: 15 đoạn, tỉ lệ đỉnh âm tiết/âm tiết kịch bản 0,89–1,06. Lần đầu S03-02 (1,10), S03-03 (1,08), S05-03 (1,09) hơi dư nên thử riêng 4 lượt từng câu: S03-02 (1,05/1,05/0,95/0,90) giữ t3; S03-03 (1,04/1,04/1,04/1,08) giữ t1; S05-03 (1,00/0,91/1,09/1,00) giữ t1; lượt bỏ chuyển sang recordings_loai. Mép đầu 0,02–0,08 s. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có đồng hồ, điện thoại, chữ '1 video = 1 tiếng?', nhãn loạt, Khỉ thắc mắc; câu đầu 2,5 s có 'Bạn'; câu hỏi và lời hứa 'hai con chim bồ câu' xong ở 6,3 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn; S03-03 dài 6,2 s đã tách hai khung theo hai câu. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng là giọng thật (to-animatic, 'nguồn lời: scratch'); tổng 59,5 s (bản Reels: câu cuối 2,04 s) so với ước lượng 59,0 s. |
