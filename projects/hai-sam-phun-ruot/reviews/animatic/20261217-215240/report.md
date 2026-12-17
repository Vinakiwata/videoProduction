# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** hai-sam-phun-ruot
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-17T21:52:40+07:00 · **Chốt:** 2026-12-17T21:52:41+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:17d56991df81` |
| `02_design/storyboard.yaml` | `172fcda257d1addd` |
| `01_script/script.yaml` | `849ecb717f01165f` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 70.867s, tiếng 70.900s, lệch 0.033s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 70.867s, timing 70.900s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Animatic theo ước tính (70,9 s): mỗi đoạn 2,0–4,0 s, câu trả lời đầu 'mọc lại trong khoảng sáu tuần' ở ~7–10 s (trước 20 s), câu móc giữa 'chưa phải chiêu lạ nhất' ở ~29 s; không đoạn dồn. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Tắt tiếng chỉ xem tờ khung mỗi 3 s: chữ đi đúng mạch phun cả ruột → không phải tự sát → vẫn sống? → mọc lại 6 tuần → chậm không vũ khí → da cứng → chiêu cuối → bóp thân → mềm rồi rách → đẩy ra → còn nữa → dài gấp 20 → dính có độc → bò đi → thằn lằn → dải màng → 6 tuần như mới → thở bằng hậu môn → cây hô hấp → 4 cốc → cá → đừng bóp → ếch. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nghe (đọc phụ đề dưới khung): lời tự đủ nghĩa, chủ ngữ rõ ('hải sâm', 'nó'), mỗi câu một ý; chưa có giọng thật, sẽ dựng lại khi có giọng. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có chữ 'phun cả ruột ra ngoài' + nhãn loạt #19 và câu móc từ giây 0; máy quay zoom_in, đổi khung ở ~3 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Bố cục và nhịp khớp storyboard đã duyệt; mỗi khung một vật chính; Khỉ ở S01-03, S03-01, S05-01 và logo kết. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính 4,58 âm tiết/giây từ hồ sơ kênh; chưa có giọng thật — sẽ thay bằng giọng thật sau vòng thu và duyệt lại. |
