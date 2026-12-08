# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** lo-cua-so-may-bay
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-03T21:39:44+07:00 · **Chốt:** 2026-12-03T21:39:46+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:c20f8de0783d` |
| `02_design/storyboard.yaml` | `eab53c9a6374e831` |
| `01_script/script.yaml` | `26b1b0fd03f7a119` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 108.867s, tiếng 108.904s, lệch 0.037s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 108.867s, timing 108.904s, lệch 0.037s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 108,9 s dựng trên giọng thật (nguồn lời: scratch = 24 đoạn vieneu-mac đã xử lý) qua tờ khung mỗi 4 s (/tmp/lc_atc2.png, 1–105 s), đối chiếu timing.yaml. 31 khung, ngắn nhất S02-06-c 1,9 s ('chìa khoá!', 2 từ), dài nhất S02-01-a 5,7 s (chữ vào ở 1,7 s, máy bay nhún, mây trôi). Hình khớp câu đang đọc ở mọi mốc: 1–5 s 'nhìn sát mép dưới: một lỗ thủng nhỏ'; 9 s 'nhưng nó giữ bạn an toàn'; 13–17 s không khí loãng; 21 s núi + 2.400 m; 25 s mặt cắt thân máy bay; 29 s tờ A4 'hơn 300 kg' + Khỉ; 33 s Comet; 37 s 'nứt từ góc ô cửa vuông'; 41 s 'luôn bo tròn'; 45 s 'một phần hỏng: vẫn còn dự phòng'; 49 s '3 lớp nhựa trong'; 53 s lớp trong; 57 s lớp giữa; 61 s 'sao lại khoan thủng?'; 65–69 s lỗ nối khe với khoang; 73 s lực dồn lớp ngoài; 74,1 s khiên + Khỉ; 77–81 s 'lớp ngoài nứt: lớp giữa gánh thay'; 85 s 'nếu hỏng: lớp ngoài trước'; 89 s hơi ẩm; 93–97 s 'khoan có chủ đích'; 101 s 'lần tới bay: tìm nó!'; 102 s bình luận; 105,9 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được và có câu nhử bằng chữ: 'một lỗ thủng nhỏ' → 'cao 10 km mà cửa sổ thủng?' → 'nhưng nó giữ bạn an toàn' (lời hứa) → không khí loãng, núi 2.400 m, 'hơn 300 kg', lặp lại, Comet nứt góc → 'chìa khoá!' → 3 lớp → 'sao lại khoan thủng?' (câu nhử thứ hai) → khe khí, bằng nhau, lực dồn lớp ngoài → khiên dự phòng → 'lớp ngoài nứt: lớp giữa gánh thay' → 'nếu hỏng: lớp ngoài trước' → hơi ẩm → 'không phải lỗi!' → 'lần tới bay: tìm nó!' → bình luận → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Giọng thật đã có (vieneu-mac, Xuân Vĩnh +2,5 nửa cung, 3 lượt mỗi câu, 108,9 s, trung vị 4,47 âm tiết/giây). Kiểm bằng đếm đỉnh âm tiết từng đoạn so với kịch bản: 22/24 đoạn tỉ lệ 0,86–1,08; S02-04 0,75 và S03-05 0,82 nhưng thời lượng và tốc độ bình thường (2,64 s ở 4,55 âm tiết/giây; 2,20 s ở 5,01) — các âm nối liền ('lặp lại', 'cất cánh, hạ cánh') gộp đỉnh, không thiếu chữ. Chỉ nghe vẫn hiểu mạch; 'a bốn', 'cô mét' và các số đọc thành chữ. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (giọng thật): 0 s ảnh bìa (chữ 'CỬA SỔ MÁY BAY / BỊ THỦNG?' vẽ sẵn trong vùng an toàn, kính lúp soi lỗ, Khỉ thắc mắc, logo) + whoosh; 1 s cửa sổ cận với lời mời 'Lần tới ngồi cạnh cửa sổ máy bay, hãy nhìn sát mép dưới tấm kính' + whoosh, vòng vàng bật khoanh lỗ ở khoảng 4,6 s (70 % của khung 5,2 s) đúng lúc lời 'một lỗ thủng nhỏ xíu'; 6,2 s lời nghịch lý 'một lỗ thủng trên cửa sổ nghe thật đáng sợ' rồi lời hứa 'chính nó đang giữ bạn an toàn'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 5 cảnh đúng kịch bản đã duyệt (móc → cửa sổ chịu gì → ba lớp → lỗ làm gì → kết); mọi asset đã vẽ thật và ghép đúng ô (design ĐẠT); cảnh bạn nhỏ và sơ đồ chu kỳ bay đã xem riêng ở cỡ lớn và sửa (tay chỉ gần lỗ; mặt cắt thân có ghế để không giống mặt trời). |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật (scratch_voice), tổng 108,9 s trong ±15% của 110 s; script estimate lại ở 4,47 âm tiết/giây (không đổi), design lint SẠCH với thời lượng mới. Timeline sẽ thêm nhịp thở 0,4 s/0,8 s. |
