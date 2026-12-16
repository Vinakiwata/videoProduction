# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** bo-namib
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-17T00:33:53+07:00 · **Chốt:** 2026-12-17T00:33:55+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:586aca4818d3` |
| `02_design/storyboard.yaml` | `7127f04c18727b97` |
| `01_script/script.yaml` | `a3059b6578de2436` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 75.200s, tiếng 75.259s, lệch 0.059s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 75.200s, timing 75.259s, lệch 0.059s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Animatic dựng lại theo giọng thật (75,3 s, nguồn scratch). Các đoạn dài nhất S08-02 và S06-01 dưới 6 s; timeline sẽ thêm nghỉ giữa cảnh 1,1 s nên thành phẩm dự kiến 84–88 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Thứ tự hình không đổi so với lần duyệt trước; mạch đọc được không cần lời: bọ chổng người → mưa ít → biển sinh sương → đêm lên đỉnh → nghiêng 23° → kính lúp giọt lăn vào miệng → 20 lít → buồng sương → hạn hán → lưới Ma rốc. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Lời khớp kịch bản: số âm tiết đếm được so với kịch bản 0,82–1,06 ở 22 đoạn. Thấp nhất là S08-06 (0,82), câu kêu gọi đọc liền Khỉ Khám Phá. Chủ dự án nghe kiểm lần cuối. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0 s: bọ chổng người trong sương, sương trôi, zoom_in, có whoosh; lời móc bắt đầu ngay 0 s; 2 s đổi sang ống đo mưa. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Thời lượng thật nằm trong khung 75–90 s, không cần cắt hay đổi thứ tự. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | voice_source = scratch: 22 đoạn giọng VieNeu thật (Xuân Vĩnh, 4 lượt mỗi câu). |
