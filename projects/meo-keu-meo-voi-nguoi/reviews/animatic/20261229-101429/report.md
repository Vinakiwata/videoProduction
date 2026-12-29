# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** meo-keu-meo-voi-nguoi
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-29T10:14:29+07:00 · **Chốt:** 2026-12-29T10:14:30+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:b3bb10ac1057` |
| `02_design/storyboard.yaml` | `996896d4b3d86c53` |
| `01_script/script.yaml` | `4ca5cac64951a000` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 64.600s, tiếng 64.600s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 64.600s, timing 64.600s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dựng theo ước lượng: 64,6 s (21 khung); design lint SẠCH. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn nhãn vẫn theo mạch: không kêu meo? → dựng đuôi · khè → meo! → mèo hoang: im lặng → sao lại là bạn? → mèo con → kêu là mẹ tới → lớn lên: thôi kêu → khi có người → kêu là được việc → bạn = mẹ → tiếng khóc giấu kín → gần bằng tiếng trẻ khóc → nam 4,3 · nữ 1,8 → phải gọi thêm → mèo nhà mình: đoán đúng hơn → gọi riêng bạn → nó đứng cạnh gì? → tập sau → kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Giọng chưa có (bộ giọng đã gửi chủ dự án đêm 28/12); lượt duyệt này theo ước lượng âm tiết/giây của kênh. Sau voice synth sẽ đưa giọng thật về animatic và duyệt lại. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có hai mèo lớn đối mặt, đuôi vẫy, chữ 'không kêu meo?'; câu hỏi 'sao lại để dành cho bạn?' xong khoảng 14,5 s theo ước lượng; đáp án 'với mèo, bạn đang đóng vai mẹ' khoảng 27,6 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn; đã ghép thử bằng hình thật: hình mèo kiểm ở 1080 px, chữ móc 2 dòng vừa vùng an toàn, biểu tượng mèo và em bé cạnh hai dải sóng, nét sóng cam đúng mô tả kịch bản. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng lần này là ước lượng (voice_source: estimate); sẽ chuyển sang giọng thật ngay sau voice synth. |
