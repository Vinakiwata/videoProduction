# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** sau-rieng-loi-moi
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-17T11:29:46+07:00 · **Chốt:** 2026-12-17T11:29:47+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 97/100

11 mục: 9 đạt, 1 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## Nên cải thiện (không chặn cổng)

- **ATC-C06 Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính:** Nhịp đang theo ước tính âm tiết (voice_source = estimate). → Kiểm lại nhịp ở cổng voice và timeline khi có giọng VieNeu từ máy chủ dự án.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:46104a8a4d98` |
| `02_design/storyboard.yaml` | `86ac986b441d6e8f` |
| `01_script/script.yaml` | `2f442c3fc190a019` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 78.800s, tiếng 78.800s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 78.800s, timing 78.800s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem tờ khung mỗi 3 s (~79 s): khung đổi đều 1,6–4,9 s; S02-01→S02-04 bốn bước cơ chế mỗi bước 2,5–4,4 s, không dồn. Đoạn dài nhất S08-01 ~5,7 s có làn mùi bay và thú nhún trong hình thật. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Che lời, chỉ đọc chuỗi hình và chữ: không dành cho bạn → bị cấm lên tàu xe → mùi trứng thối? → lúc quả rơi → giải mã gen → nhiều gen làm mùi → họ hàng ca cao → chín càng nồng → bay rất xa → khách được mời → mang hạt đi → chuông báo đồ hỏng → lời gọi đã chín → sầu riêng không mùi → nứt trên cây → rơi mới nứt → ngoài chợ → Monthong/Musang King → ngửi rãnh gai → đậm là chín → non thì không mùi → thư mời cho cả khu rừng. Mạch hiểu được không cần lời. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | manifest.voice_source = estimate, chưa có giọng; kiểm ở cổng voice và mix. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0 s: quả sầu riêng dưới gốc, làn mùi bay, máy quay phóng, chữ 'không dành cho bạn' + whoosh; 1,6 s đổi sang phố có biển cấm; 6,2 s câu hỏi + Khỉ thắc mắc + pop; trả lời đầu tiên lúc ~15,4 s (nhiều gen làm mùi). |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | 8 phần một mạch nhân quả; ước tính ~79 s, giọng thật dự kiến ~87 s, trong khung 75–90 s. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ❌ Trượt | Nhịp đang theo ước tính âm tiết (voice_source = estimate). |
