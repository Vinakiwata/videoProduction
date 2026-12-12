# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ca-map-greenland
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-12T22:01:22+07:00 · **Chốt:** 2026-12-12T22:01:23+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:d5e1baf4359f` |
| `02_design/storyboard.yaml` | `e7b5c0342753b979` |
| `01_script/script.yaml` | `9adee03f1396703d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 72.133s, tiếng 72.181s, lệch 0.048s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 72.133s, timing 72.181s, lệch 0.048s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 72,2 s dựng với giọng thật (scratch = 17 đoạn vieneu-mac), 17 khung; đối chiếu ảnh ghép hình thật (/tmp/gl/c1–c2.png) với lời từng câu: cá mập lớn cùng câu móc; đồng hồ cát cùng '150 tuổi'; giấy khai sinh cùng 'làm sao biết'; vòng gỗ/đốt sống cùng 'đếm vòng'; đốt sống trơn cùng 'quá mềm'; thước cùng '1 xăng ti mét'; chấm sáng mắt cùng 'một thứ chưa từng thay đổi'; mặt cắt mắt cùng 'lõi thuỷ tinh thể'; đường cacbon cùng 'thử bom'; 28 con cùng 'ba con nhỏ nhất'; thước 5 m cùng '272 năm'. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: cá mập già dưới băng → đồng hồ cát → giấy khai sinh trống, Khỉ thắc mắc → đếm vòng? không có vòng → đo dài? quá chậm → chấm sáng trong mắt → mặt cắt mắt → hạt vào lõi → đường cacbon vọt → 3 con nhỏ cam → tính ngược → con lớn 5 m → vẫn bơi dưới băng → chim → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã có giọng thật: voice_source = scratch (17 đoạn, 24 câu vieneu-mac, 3 lượt mỗi câu). Tỉ lệ âm tiết đếm/kịch bản 0,89–1,00 từng đoạn; tốc độ trung vị 4,6 âm tiết/giây; design lint SẠCH với giọng thật. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là cá mập lớn dưới băng, chữ móc 5 từ 80 px + nhãn loạt 'Động vật kỳ lạ #7'; lời vào từ 0 s cùng whoosh; câu 2 ở ~3 s đổi hình đồng hồ cát và tăng độ lạ (150 tuổi mới trưởng thành). |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Nhịp: đổi hình mỗi 3–6 s, mỗi khung có chuyển động lớp; câu hỏi mới mỗi 4–8 s ở nửa đầu; lời giải từ ~37 s (sau nửa video) theo luật 12/12. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Kết: câu chốt quay lại cảnh khung 0, teaser tập sau, màn kết logo + 'Cảm ơn bạn đã xem!' + nút THEO DÕI. |
