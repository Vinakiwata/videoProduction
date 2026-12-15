# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** gau-bac-cuc
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-15T12:40:51+07:00 · **Chốt:** 2026-12-15T12:40:52+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:d8ef3025a38e` |
| `02_design/storyboard.yaml` | `b215bf1801cb9f38` |
| `01_script/script.yaml` | `d84e613bb21c42f7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 51.333s, tiếng 51.396s, lệch 0.063s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 51.333s, timing 51.396s, lệch 0.063s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 51,4 s dựng với giọng thật (15 đoạn vieneu-mac), 16 khung; đối chiếu ảnh ghép hình thật (/tmp/gb/c1–c2.png) với lời từng câu: sợi lông trong suốt cùng 'không hề có màu trắng'; da lộ đen cùng 'da nó màu đen'; dấu hỏi cùng 'trắng tinh?'; gấu xanh cùng 'hoá xanh lá'; ống hút cùng giả thuyết; tia chặn cùng 'Sai!'; đá bào, bọt, tia hắt, sợi lông, gấu trắng, tảo đúng từng câu lời giải. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: gấu + sợi lông trong suốt → da đen → câu hỏi → gấu xanh → ống hút ánh sáng → sai → đá trong thành đá bào trắng → nước trong, bọt trắng → tia hắt tung → sợi lông đầy bọt → cả con gấu trắng → tảo trong lông → gấu đi → ngắt → wombat → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Giọng thật mức chốt 15/12: tempo 1,07, ngắt câu 0,3 s, câu hỏi 0,4 s, 4 lượt mỗi câu chọn lượt lên xuống nhiều nhất (--lively 1). 51,4 s, trung vị 4,65 âm tiết/giây. Design lint SẠCH. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: khung 0 là gấu to với sợi lông trong suốt phóng to, chữ 'lông không trắng!' + nhãn '#11'; lời vào từ 0 s; câu 2 đổi hình (da đen); câu hỏi chính ~4 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Nhịp: đổi hình mỗi 2–5 s; manh mối lạ (gấu xanh) ngay sau câu hỏi; ví dụ đời thường trước lời giải; khép manh mối ở cuối. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Kết: câu chốt 'chỉ trông trắng thôi' với Khỉ vui, khoảng ngắt 1 s không lời, teaser wombat, màn kết logo + 'Cảm ơn bạn đã xem!' + THEO DÕI. |
