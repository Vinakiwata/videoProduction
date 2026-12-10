# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** tom-tit-cu-dam
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-10T09:34:19+07:00 · **Chốt:** 2026-12-10T09:34:20+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:0735346bc2c3` |
| `02_design/storyboard.yaml` | `c192eab7776f269d` |
| `01_script/script.yaml` | `7cbd7c2ed97e15a6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 34.533s, tiếng 34.517s, lệch 0.016s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 34.533s, timing 34.536s, lệch 0.003s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 34,5 s dựng với giọng thật (scratch = 12 đoạn vieneu-mac), 12 khung; tờ khung mỗi 3 giây (/tmp/tt/atc.png): hộp hình và chữ khớp câu đang đọc — tôm tít đấm kính cùng câu móc; bàn tay cùng 'cỡ bàn tay'; tốc độ cùng 'ba phần nghìn giây'; lò xo cùng 'yên ngựa'; câu hỏi giữa bài; bong bóng; loé sáng; vỏ ốc; 1998; lời mời; sứa; màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (bản ghép hình thật /tmp/tt/ghep.png), mạch đọc được: tôm tít đấm nứt kính → nhỏ cỡ bàn tay → tay đấm vung siêu nhanh → nhờ lò xo bật → trúng hai lần? → bong bóng sinh ra → bong bóng vỡ loé sáng → vỏ ốc vỡ → bể cá vỡ thật năm 1998 → mời bình luận → tập sau sứa → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã có giọng thật: voice_source = scratch (12 đoạn vieneu-mac, 3 lượt mỗi câu). Câu móc 1,88 s; tỉ lệ âm tiết đếm/kịch bản 0,88–1,00; tốc độ trung vị 4,61 âm tiết/giây, không chỉnh tempo. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là tôm tít lớn duỗi càng đấm nứt kính bể, chữ móc 4 từ 80 px + nhãn loạt 'Động vật kỳ lạ #2'; lời 'Tôm tít đấm vỡ được cả kính bể cá.' vào từ 0 s cùng whoosh; câu 2 ở khoảng 2 s với bàn tay cạnh tôm tít; đổi hình tiếp ở khoảng 5 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 4 cảnh đúng kịch bản đã duyệt; asset vẽ thật và ghép đúng ô (design ĐẠT); luật khung 0, móc giữa bài, không quá 2 sơ đồ liền nhau, sơ đồ vào nhanh 0,3 s, lời kêu gọi gắn tập sau. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 34,5 s; timeline nhịp thở tự nhiên 0,3/0,6 s + đuôi 1 s về khoảng 39–40 s, trong khung 35–42 s (giữ thời lượng theo chỉ đạo 10/12 của chủ dự án). design lint SẠCH. |
