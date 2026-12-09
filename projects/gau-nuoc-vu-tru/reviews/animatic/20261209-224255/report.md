# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** gau-nuoc-vu-tru
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-09T22:42:55+07:00 · **Chốt:** 2026-12-09T22:42:57+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:e94c46b174bf` |
| `02_design/storyboard.yaml` | `7aa7fb5baeebe931` |
| `01_script/script.yaml` | `2e1f17ebec6adda4` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 34.333s, tiếng 34.325s, lệch 0.008s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 34.333s, timing 34.348s, lệch 0.015s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 34,3 s dựng với giọng thật (scratch = 13 đoạn vieneu-mac), 13 khung; tờ khung mỗi 3 giây (/tmp/gn/atc.png): hình khớp câu đang đọc — gấu nước giữa vũ trụ cùng câu móc; hạt cát; kính lúp cùng 'chưa tới một milimét'; sân rêu; câu hỏi giữa bài; tàu vũ trụ 2007; khay chân không; nhỏ nước tỉnh lại; co thành viên; đông đá 30 năm; lời mời; tôm tít; màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: gấu nước giữa vũ trụ → nhỏ hơn hạt cát → bạn nhỏ soi thấy trong rêu → rêu ngoài sân → sống sao được? → bay lên vũ trụ → nằm dưới tia vũ trụ → nhỏ nước thì tỉnh → co thành viên → đóng băng vẫn tỉnh → mời bình luận → tập sau tôm tít → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã có giọng thật: voice_source = scratch (13 đoạn vieneu-mac, 3 lượt mỗi câu). Câu móc 1,66 s; tỉ lệ âm tiết đếm/kịch bản 0,90–1,00; tốc độ trung vị 4,69 âm tiết/giây, không cần chỉnh tempo. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là gấu nước hoạt hình lớn giữa vũ trụ, chữ móc 4 từ 80 px + nhãn loạt 'Động vật kỳ lạ #1'; lời 'Gấu nước sống sót được ngoài không gian.' vào từ 0 s cùng whoosh; câu 2 ở khoảng 1,7 s với sơ đồ hạt cát; đổi hình tiếp ở khoảng 4 s (bạn nhỏ soi kính lúp). |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 4 cảnh đúng kịch bản đã duyệt; asset vẽ thật và ghép đúng ô (design ĐẠT); luật khung 0, móc giữa bài, không quá 2 sơ đồ liền nhau, lời kêu gọi gắn tập sau. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 34,3 s; timeline nhịp thở 0,3/0,6 s + đuôi 1 s về khoảng 39 s, trong khung 35–42 s; nhịp thở dài hơn video trước để móc giữa bài lùi về gần 12 s. design lint SẠCH. |
