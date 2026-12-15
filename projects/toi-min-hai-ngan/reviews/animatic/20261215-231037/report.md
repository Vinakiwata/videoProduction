# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** toi-min-hai-ngan
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-15T23:10:37+07:00 · **Chốt:** 2026-12-15T23:10:39+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:3db1c2d47ee4` |
| `02_design/storyboard.yaml` | `2118c57852d060f3` |
| `01_script/script.yaml` | `8c3aa834954e10d6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 57.200s, tiếng 57.244s, lệch 0.044s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 57.200s, timing 57.244s, lệch 0.044s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 57,2 s dựng lại với giọng thật (nguồn lời: scratch, 15 đoạn vieneu-mac) qua tờ khung mỗi 5 s (/tmp/toi_am.png), đối chiếu phụ đề: khung 0 'tỏi nguyên không mùi!' đúng câu móc; ống thông đúng câu bệnh nhân ăn qua ống; 'mùi từ đâu?' + Khỉ đúng câu hỏi chính; mìn hai ngăn, vỡ vách đúng câu cơ chế; sâu trong đất đúng câu tự vệ; cơ thể, phổi đúng câu vào máu lên phổi; bàn chải đúng câu đánh răng không hết; thớt, táo đúng hai mẹo; tép yên đúng câu kết; hành đúng câu nối. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: tỏi nguyên không mùi → không qua miệng → mùi từ đâu? → mìn hai ngăn → vỡ vách bùng mùi → vũ khí tự vệ → cắn là nổ → vào máu → thở ra từ phổi → cả ngày sau → đập rồi chờ → nhai táo sống → nổ khi bị tấn công → nổ vào mắt → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Giọng thật đã có (vieneu-mac, Xuân Vĩnh +2,5 nửa cung, 4 lượt mỗi câu, chọn lượt nhấn nhá nhất --lively 1.0); câu ngắn, nghỉ câu 0,4 s, nghỉ hỏi 0,5 s theo dặn nhịp nhàng ngắt quãng; chỉ nghe lời vẫn hiểu chuỗi 4 tầng. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: khung 0 tương phản (tép tỏi trắng, sóng mùi, nền xanh đêm), chữ 80 px, nhãn loạt, whoosh nhẹ, lời ngay khung 0 bằng khẳng định lạ (không 'Vì sao', không bảo người xem làm gì); điều lạ thứ hai về ống thông. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch đúng dàn ý chủ dự án duyệt 15/12; mọi asset đã vẽ thật và ghép đúng ô. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 57,2 s, 4,31 âm tiết/giây tính cả khoảng nghỉ (tempo 1.04). design lint SẠCH. Timeline khoá ở công đoạn sau. |
