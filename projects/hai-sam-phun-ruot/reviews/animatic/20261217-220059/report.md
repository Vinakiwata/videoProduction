# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** hai-sam-phun-ruot
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-17T22:00:59+07:00 · **Chốt:** 2026-12-17T22:01:01+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:d2156f92304f` |
| `02_design/storyboard.yaml` | `172fcda257d1addd` |
| `01_script/script.yaml` | `849ecb717f01165f` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 67.667s, tiếng 67.648s, lệch 0.019s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 67.667s, timing 67.670s, lệch 0.003s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Animatic dựng lại bằng giọng thật: 67,7 s; đoạn 1,5–4,2 s; câu trả lời đầu 'mọc lại trong khoảng sáu tuần' bắt đầu ở ~9,4 s (trước 20 s), câu móc giữa 'chưa phải chiêu lạ nhất' ở ~32,6 s; không đoạn dồn. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Tắt tiếng chỉ xem chữ khung: phun cả ruột → không phải tự sát → vẫn sống? → mọc lại 6 tuần → … → thở bằng hậu môn → đừng bóp → nuốt mồi bằng mắt?; đủ mạch ý không cần tiếng. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nghe: lời tự đủ nghĩa; đếm đỉnh âm tiết giọng thật 0,86–1,08 cho 23/24 đoạn; S05-04 0,77 nhưng cả 4 lượt đều 10–11 đỉnh, dài 2,4–2,8 s (đủ câu, đọc nhanh 5,25 âm tiết/giây làm dính âm) — ghi để chủ dự án nghe lại ở bản cuối. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có chữ 'phun cả ruột ra ngoài' + nhãn loạt #19 và câu móc từ giây 0; đổi khung ở ~3 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Bố cục khớp storyboard đã duyệt; Khỉ ở S01-03, S03-01, S05-01 và logo kết. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật vieneu-mac cho cả 24 đoạn, tốc độ trung vị 4,69 âm tiết/giây. |
