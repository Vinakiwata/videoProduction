# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-29T20:02:27+07:00 · **Chốt:** 2026-11-29T20:02:29+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:8c7d085c5316` |
| `02_design/storyboard.yaml` | `556c72563ffaaf78` |
| `01_script/script.yaml` | `ac24b13149c0caa3` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 93.600s, tiếng 93.600s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 93.600s, timing 93.600s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 93,6 s (ước tính) qua tờ khung (/tmp/sx_am.png, các mốc 3–92 s), đối chiếu timing.yaml. 21 khung, 0,6–7,5 s mỗi khung. Khung dài (S05-01 7,5 s; S04-05 6,6 s; S04-02 6,4 s; S05-02 6,2 s; S04-03 6,0 s) đều có 2–7 lượt vào hoặc chuyển động lặp; không đoạn > 4 s đứng yên. Không có 3 phần tử dồn liên tiếp dưới 0,5 s trừ các mốc dòng thời gian cố ý vào lần lượt theo lời. Timeline sẽ thêm nhịp thở và đuôi, khoảng 105 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được từ hình và nhãn: '1 TRIỆU VỆ TINH AI?!' → giấy phép đóng dấu '25/11/2026 — được phép' → tên lửa, vành đai vệ tinh quanh Trái Đất → wifi bị gạch, chip AI 'trung tâm dữ liệu AI trên trời' → Trái Đất vệ tinh thưa 'hiện có khoảng 17.000' → 1 khối vs 60 khối 'gấp gần 60 lần' → dải quỹ đạo 'Starmind, 500–1.000 km' → 'nhà kho đầy máy tính', 'tốn điện, tốn nước' → ngày đêm 'nắng gần như liên tục' → vệ tinh, laser '175 kW' → nhiệt kế 'vũ trụ không lạnh?' → 'chỉ toả nhiệt bằng bức xạ' → tản nhiệt và 4 sân bóng rổ → quỹ đạo giao nhau '10.000 lần' → biển phản đối, 'kế hoạch rác: chưa duyệt' → dòng thời gian 2026–2040 → 'được phép, chưa chắc làm được' → 'Bạn nghĩ sao? Bình luận nhé!' → THEO DÕI. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | Animatic dựng theo thời lượng ước tính (nguồn lời: estimate), chưa có giọng — mục chỉ nghe chấm lại khi animatic dựng với giọng thật sau vòng giọng đọc. Lời đã kiểm khi duyệt kịch bản: mỗi câu nêu chủ thể, số đọc thành chữ, tên nước ngoài có cách đọc, 'AI' nói là 'trí tuệ nhân tạo'. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: 0 s ảnh bìa đặc biệt làm lại ('1 TRIỆU', 'VỆ TINH AI?!', TIN NÓNG, Trái Đất nhìn từ quỹ đạo, dòng sông ánh sáng vệ tinh, vệ tinh lớn, Khỉ ngạc nhiên, logo, whoosh); 1 s giấy phép trượt lên, chữ '25/11/2026 — được phép'; khoảng 2,6 s con dấu tích đóng + pop đúng 'cho phép'; khoảng 3,7 s tên lửa phóng, 4,1 s vành đai vệ tinh bung quanh Trái Đất. Câu móc là tin gây sốc 'một triệu vệ tinh', rồi lật kỳ vọng 'không phải để phát internet'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản; mọi asset (31 SVG + 4 PNG linh vật) đã vẽ thử và ghép đúng ô bằng hình thật trước khi duyệt thiết kế; đã làm vành đai vệ tinh ở ảnh bìa dày và sáng hơn, sửa nửa đêm Trái Đất bị chìm vào nền. Việc còn lại là tinh chỉnh vẽ ở Tool 06. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính 4,55 âm tiết/giây (tốc độ thật đo ở 2 video trước, đã ghi vào hồ sơ kênh). Rủi ro: giọng thật lệch tốc độ thì khung co giãn — sẽ chạy voice to-animatic, dựng lại animatic với giọng thật rồi duyệt lại trước timeline. |
