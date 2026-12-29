# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** meo-keu-meo-voi-nguoi-reels
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-29T15:57:08+07:00 · **Chốt:** 2026-12-29T15:57:09+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:03b1c880de6c` |
| `02_design/storyboard.yaml` | `9d98a76590d91144` |
| `01_script/script.yaml` | `a2dc6bb9964b6b0c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 64.467s, tiếng 64.504s, lệch 0.037s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 64.467s, timing 64.504s, lệch 0.037s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dựng lại từ giọng thật: lời 64,5 s, trung vị 4,88 âm tiết/giây; design lint vẫn SẠCH với độ dài thật (DSN-A07 đạt). |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn nhãn vẫn theo mạch: 0 tiếng meo → im lặng → meo! meo! meo! → học kêu meo từ đâu? → mèo con kêu suốt → gọi mẹ → mùi, dáng, chạm mũi → bạn là mèo mẹ → kêu là được đáp → gọi mẹ, giữ lại gọi bạn → tiếng khóc trong tiếng gừ → 50 người nghe thử → bỏ tiếng khóc: bớt gấp → mỗi nhà một kiểu meo → chớp mắt thật chậm → mèo chớp lại → tập sau → kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã đo giọng thật: 19 đoạn, tỉ lệ đỉnh âm tiết/âm tiết kịch bản 0,89–1,07; riêng câu kêu gọi S05-06 13/12 = 1,08 ở cả 4 lượt sau xử lý (lượt thô t2 12/12, đã giữ riêng t2), cùng câu đọc ở các tập trước cho 11–13 đỉnh do phụ âm 'Kh', 'S' tạo đỉnh phụ, không phải đọc thừa. Mép đầu 0,02–0,06 s. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có hai mèo lớn đối mặt, đuôi vẫy, chữ '0 tiếng meo'; câu hỏi S01-04 xong khoảng 10 s; đáp án S03-02 'bạn giống như mèo mẹ' bắt đầu khoảng 24 s, sau giây 15. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn trước khi dựng hoạt ảnh: mọi nhãn đủ thời gian đọc với giọng thật (design lint SẠCH). |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng là giọng thật (to-animatic, manifest 'scratch'); lời 64,5 s so với ước lượng 67,4 s. |
