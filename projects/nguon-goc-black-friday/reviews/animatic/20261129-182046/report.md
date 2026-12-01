# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** nguon-goc-black-friday
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-29T18:20:46+07:00 · **Chốt:** 2026-11-29T18:20:48+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:5b5030bb51a0` |
| `02_design/storyboard.yaml` | `d2436cd522d8924b` |
| `01_script/script.yaml` | `0fcf554b4f916a19` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 97.400s, tiếng 97.400s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 97.400s, timing 97.400s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 97,4 s (ước tính) qua tờ khung (/tmp/bf/am.png, các mốc 3–95 s), đối chiếu timing.yaml. 25 khung, 0,6–6,4 s mỗi khung. Khung dài (S02-04 6,4 s; S07-01 5,8 s; S05-01 5,3 s; S01-02 và S03-02 5,1 s) đều có 3–8 lượt vào hoặc chuyển động lặp; không đoạn > 4 s đứng yên. Không có 3 phần tử dồn liên tiếp dưới 0,5 s trừ ba biểu tượng S04-04 cố ý bật lần lượt theo ba từ. Timeline sẽ thêm nhịp thở và đuôi, khoảng 108 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được từ hình và nhãn: phố giảm giá 'Black Friday = Thứ Sáu Đen' → mây đen, lịch đen 'Sao lại "đen"?' → sổ sách 'lỗ = đỏ, lãi = đen' → 'từ đỏ sang đen' → dòng thời gian '1961: đã có tên' / '1981: sổ sách' → mây sét 'đen = tai hoạ' → lịch cũ 'Thứ Sáu 24/9/1869' → vàng, giá lên rồi sụp 163/133 → bản đồ 'Philadelphia' → lịch tháng 11 'ngày sau Lễ Tạ ơn' → phố kẹt xe, chật người → cảnh sát và ba biểu tượng → lịch đen 'Black Friday = ngày tồi tệ' → 'Big Friday' bị gạch → sổ sách có nơ 'một câu chuyện đẹp hơn' → lan khắp bản đồ, địa cầu → tin đồn bị gạch, '1865 / 1960, cách nhau gần 100 năm' → 'đen vì kẹt xe, không vì tiền lãi' → kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | Animatic dựng theo thời lượng ước tính (nguồn lời: estimate), chưa có giọng — mục chỉ nghe chấm lại khi animatic dựng với giọng thật sau vòng giọng đọc. Lời đã kiểm khi duyệt kịch bản: mỗi câu nêu chủ thể (cửa hàng, cảnh sát, chủ cửa hàng, nhà đầu cơ), số đọc thành chữ, từ tiếng Anh có cách đọc. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: 0 s ảnh bìa (câu hỏi 'Vì sao gọi là Thứ Sáu ĐEN?', tờ lịch đen, Khỉ, whoosh); 1 s phố mua sắm, túi đồ trồi lên; khoảng 2,5 s nhãn % đỏ bật + pop và chữ 'Black Friday = Thứ Sáu Đen'; 5,4 s mây đen kéo tới, lịch đen bật. Câu móc là nghịch lý 'ngày mua sắm vui vẻ lại mang cái tên đáng sợ'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 7 cảnh đúng kịch bản đã duyệt; mọi asset (37 SVG + 4 PNG linh vật) đã vẽ thử và ghép đúng ô bằng hình thật trước khi duyệt thiết kế, đã phóng to các khung sơ đồ còn trống (thanh năm, mây sét, lịch tháng, biểu tượng). Việc còn lại là tinh chỉnh vẽ ở Tool 06. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính 4,55 âm tiết/giây (tốc độ thật đo ở video trước, đã ghi vào hồ sơ kênh). Rủi ro: giọng thật lệch tốc độ thì khung co giãn — sẽ chạy voice to-animatic và dựng lại animatic với giọng thật rồi duyệt lại trước timeline. |
