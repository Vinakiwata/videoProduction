# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ca-heo-ngu
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-16T08:45:39+07:00 · **Chốt:** 2026-12-16T08:45:40+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:87fbd3834a2d` |
| `02_design/storyboard.yaml` | `742b9b3b0728ae13` |
| `01_script/script.yaml` | `2c9d14b7d10403d9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 51.800s, tiếng 51.797s, lệch 0.003s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 51.800s, timing 51.802s, lệch 0.002s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 51,8 s dựng lại với giọng thật (nguồn lời: scratch, 14 đoạn vieneu-mac), đối chiếu phụ đề: khung 0 'ngủ say là chết!' đúng câu móc; sóng âm + 'ngủ lúc nào?' + Khỉ đúng câu 15 ngày và câu hỏi chính; đồng hồ, bãi cát đúng hai giả thuyết sai; một mắt mở đúng manh mối; não chia đôi, mắt canh chừng, đổi ca đúng cơ chế; xe khách, ngoi thở, mẹ con đúng lời giải; trăng đúng câu kết; hồng hạc đúng câu nối. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: ngủ say là chết → ngủ lúc nào? → cần ngủ 8 tiếng → lên bờ? không → một mắt mở → nửa não ngủ → mắt canh chừng → đổi ca → thay nhau cầm lái → nhớ để thở → mẹ kéo con đi → nửa ngủ, nửa thức → hồng hạc → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Giọng thật đã có (vieneu-mac, Xuân Vĩnh +2,5 nửa cung, 4 lượt mỗi câu, chọn lượt nhấn nhá nhất --lively 1.0); câu ngắn, nghỉ câu 0,4 s, nghỉ hỏi 0,5 s; chỉ nghe lời vẫn hiểu mạch. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: khung 0 tương phản (cá heo xám, biển xanh đậm), chữ 80 px, nhãn loạt, whoosh nhẹ, lời ngay khung 0 bằng khẳng định lạ nhắc 'bạn' (không 'Vì sao', không bảo người xem làm gì, không lý lịch); điều lạ thứ hai và câu hỏi chính trước giây 8. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch đúng dàn ý chủ dự án duyệt 16/12; mọi asset đã vẽ thật và ghép đúng ô. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 51,8 s, 4,46 âm tiết/giây tính cả nghỉ (tempo 1.04). design lint SẠCH. Timeline khoá ở công đoạn sau. |
