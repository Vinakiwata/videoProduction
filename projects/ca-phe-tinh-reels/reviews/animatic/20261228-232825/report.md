# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ca-phe-tinh-reels
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-28T23:28:25+07:00 · **Chốt:** 2026-12-28T23:28:26+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:e41544f95308` |
| `02_design/storyboard.yaml` | `16153f847cd7851d` |
| `01_script/script.yaml` | `45f93feacc718a16` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 63.200s, tiếng 63.189s, lệch 0.011s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 63.200s, timing 63.225s, lệch 0.025s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dựng lại từ giọng thật: lời 63,2 s (bản Reels, câu cuối Khỉ Khám Phá), trung vị 4,6 âm tiết/giây; design lint vẫn SẠCH với độ dài thật (DSN-A07 đạt). |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn nhãn vẫn theo mạch: 2 calo → 105 calo → tỉnh hẳn? → lấy gì làm bạn tỉnh? → một lời nhắn → adenosine → chìa và ổ khoá → mệt rồi! → chìa giả → lời nhắn bị chặn → chặn lời nhắn mệt → cà phê + ngủ 15 phút → dọn bớt chìa cũ → chỉ bị hoãn → 5 tiếng còn một nửa → ly cuối trước 6 tiếng → tập sau → kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã đo giọng thật: 19 đoạn, tỉ lệ đỉnh âm tiết/âm tiết đọc 0,86–1,07 (tính 'a đê nô xin' 4 và 'ca phê in' 3 âm tiết, 'calo' 2). Ba đoạn lệch lần đầu được thử riêng từng lượt: S01-04 giữ lượt 1 (10/11), S04-03 bỏ lượt s2_t3, S05-01 bỏ s1_t1 (5/8 đỉnh, đọc sót) và s2_t2, s2_t3 (thừa), còn 23/24 và 17/16. Mép đầu 0,02–0,08 s. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có ly phin nhỏ giọt và chữ '2 calo'; câu hỏi S01-04 xong khoảng 10,5 s (2,98 + 1,64 + 3,45 + 2,42 s lời, chưa tính nhịp thở); đáp án 'chìa giả' S03-01 bắt đầu khoảng 22 s, sau giây 15. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn trước khi dựng hoạt ảnh: các khung dài nhất S05-02 (5,24 s), S04-03 (5,09 s), S04-01 (5,0 s) đều có chuyển động riêng; mọi nhãn đủ thời gian đọc. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng là giọng thật (to-animatic, manifest 'scratch'); lời 63,2 s (bản Reels) so với ước lượng 63,3 s. |
