# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** cu-khong-dao-mat
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-23T22:56:17+07:00 · **Chốt:** 2026-12-23T22:56:19+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:59c7d8ff8007` |
| `02_design/storyboard.yaml` | `03c1b0a169612ef6` |
| `05_timeline/timeline.yaml` | `70cd9979f772981e` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 22 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 18 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 3 màu/hình (≤ 4); 14 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 14 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 34 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 0 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard 22 asset = assets.yaml 22 mục: 14 cảnh SVG, 3 hình minh hoạ (ô X quang nhỏ, mũi tên gạch, cung 270°), nút THEO DÕI, 4 PNG linh vật chép từ kho kênh (logo màn kết đổi sang Khỉ Hỏi Vì Sao 23/12/2026). Ghép đủ 21 khung bằng hình thật. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem tờ hình và tờ ghép 21 khung. Đã sửa trước khi duyệt: đốt sống phóng to tràn mép phải vùng an toàn (thu lại, tâm x 243); con khỉ teaser lẫn màu đá (đổi lông nâu, mông đỏ nằm trên mặt đá); cung 270° nhỏ và lệch vào trong đầu (đặt lại tâm trùng đầu cú); Khỉ che vòng số 2 ở S03-03-b (dời sang trái). Cú vẽ như cú lợn rừng: đĩa mặt viền nâu, mắt cam con ngươi tối, ngực vằn, chân lông bám cành. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động có chu kỳ khác nhau: mặt cú trượt ngang 26 px trong 3,2 s (như quay đầu), sao nhấp nháy 1,6 s, vòng xương sáng tắt 0,9–1 s, chấm máu chạy dọc động mạch 0,7 s, động mạch (bán kính 16 px) lắc 34 px ngang, 18 px dọc trong lỗ đốt sống mỗi 0,9 s, vạch đo khoảng trống sáng tắt 0,8 s (tăng sau khi render đo đứng hình 4,6 s ở 40,7 s), túi máu phồng 0,8 s, máu đi vòng qua cầu nối 0,55 s, tia nhìn nét đứt chạy, dấu hỏi nhún 1 s. Lượt vào theo storyboard (fade, pop, draw cho cung 270°). |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung một chuyển động chính gắn với lời: S01-03 mặt cú đảo qua lại và cung 270° vẽ ra; S03-02, S04-02 chấm máu chạy lên não; S04-01 động mạch lắc trong lỗ rộng; S04-03 túi máu phồng xẹp; S04-04 máu đi đường vòng qua cầu khi một nhánh bị kẹp. Nền (sao, lá) biên độ nhỏ. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Cảnh có khối bằng gradient trong scene_palette (≤ 16 màu, ANI-A03 đạt); hình minh hoạ dùng màu nhận diện; cú dùng chung hàm cu_than/cu_dau/cu_mat ở cả ba cảnh có cú. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là SVG vector, viewBox theo tỉ lệ ô (cảnh 540×960; ô X quang 600×495 cho ô 56%×26%; cung 500×500 cho ô 60%×33,75%); linh vật PNG 512 px hiện ở 216 px. |
