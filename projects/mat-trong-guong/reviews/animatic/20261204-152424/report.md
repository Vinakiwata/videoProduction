# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** mat-trong-guong
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-04T15:24:24+07:00 · **Chốt:** 2026-12-04T15:24:26+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:58ea69d7fd6d` |
| `02_design/storyboard.yaml` | `bc6bd9886313920e` |
| `01_script/script.yaml` | `18fc33c76c921552` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 49.067s, tiếng 49.066s, lệch 0.001s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 49.067s, timing 49.100s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 49,1 s (nguồn lời: ước tính theo âm tiết, 4,5 âm tiết/giây) qua tờ khung mỗi 3 s (/tmp/mg_atc.png, 1–46 s), đối chiếu timing.yaml. 17 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s 'người khác chưa từng thấy' (gương); 4 s 'bản lật!' (gương cạnh ảnh); 7 s 'vì sao ảnh trông lạ?'; 10 s 'giơ tay phải thử xem'; 13 s 'đổi bên hết!'; 16 s 'não thích cái quen'; 19 s '1977: một thí nghiệm'; 22 s 'ảnh thật hay ảnh lật?'; 25–28 s 'mình: ảnh lật / bạn bè: ảnh thật' + Khỉ; 31 s 'não lén tô đẹp'; 34 s 'nhận bản đẹp hơn là mặt mình' + Khỉ; 37 s 'bạn không xấu đi!'; 40 s 'người khác thấy thế'; 43 s 'lật ảnh thử: gương hay ảnh?'; 46 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: 'người khác chưa từng thấy' (câu móc) → 'bản lật!' → 'vì sao ảnh trông lạ?' → giơ tay, không ai đối xứng, đổi bên hết → não thích cái quen → thí nghiệm 1977 và kết quả → 'não lén tô đẹp' → thí nghiệm 2008 → 'bạn không xấu đi!' → 'người khác thấy thế' → 'lật ảnh thử: gương hay ảnh?' → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng 12 đoạn sẽ gửi chủ dự án — điểm dừng 1). Chỉ nghe kịch bản vẫn hiểu mạch: câu đầu là điều bất ngờ, câu hai trả lời ngay; số đọc thành chữ; không có tên nước ngoài. Sẽ duyệt lại cổng này trên giọng thật. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): không ảnh bìa tĩnh — khung 0 đã là gương có bạn nhỏ, chữ 'người khác chưa từng thấy' 80 px và Khỉ hiện sẵn, lời 'Gương mặt bạn thấy mỗi ngày, người khác chưa từng thấy.' vào từ 0 s cùng whoosh; 2,5 s cắt sang gương cạnh tấm ảnh 'bản lật!' đúng lời 'Vì trong gương là một bản lật'; 4,6 s tấm ảnh với lời hứa 'vì sao ảnh chụp của bạn trông lạ đến vậy'. Thay đổi hình lớn ở 2,5 s và 4,6 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 5 cảnh đúng kịch bản đã duyệt (móc → gương lật → não thích bản quen → não tô đẹp → kết); mọi asset dùng lại từ bộ hình đã duyệt và render đạt của guong-va-anh, ghép đúng ô (design ĐẠT); khung móc đã đổi từ mặt cận sang gương có khung để nhận ra ngay là gương ở khung 0. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (tổng 49,1 s trong ±15% của 55 s; timeline thêm nhịp thở sẽ về gần 55 s). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint SẠCH. Timeline chưa khoá: sẽ dựng lại animatic trên giọng thật rồi duyệt lại. |
