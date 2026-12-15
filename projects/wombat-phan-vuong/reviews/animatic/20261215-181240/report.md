# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** wombat-phan-vuong
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-15T18:12:40+07:00 · **Chốt:** 2026-12-15T18:12:42+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:b33d515a0c8c` |
| `02_design/storyboard.yaml` | `5f77c1111fef4c9e` |
| `01_script/script.yaml` | `9a38f5b80c9da8fe` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 46.733s, tiếng 46.720s, lệch 0.013s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 46.733s, timing 46.734s, lệch 0.001s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 46,7 s dựng lại với giọng thật (nguồn lời: scratch, 13 đoạn vieneu-mac) qua tờ khung mỗi 4 s (/tmp/wb_am.png, 1–45 s), đối chiếu timing. 14 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s khung 0 'phân khối vuông!' với câu móc; 5 s đống khối 'cả trăm viên'; 9 s lỗ vuông bị gạch đúng câu 'Lỗ hình vuông chăng? Không!'; 13–17 s đoạn ruột cuối đúng câu xe tông/thành hình ở đoạn cuối; 21–25 s bóng trong ruột đúng câu bơm bóng; 29 s túi vuông đúng 'chỗ mềm bị ép phẳng'; 33 s mặt cắt ruột đúng 'ruột wombat cũng vậy'; 37–41 s wombat bên đá đúng 'nằm yên trên đá'; 45 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: phân khối vuông → cả trăm viên → góc vuông? → lỗ vuông? không / xương? không → đoạn ruột cuối → chỗ cứng, chỗ mềm → túi có que kem → mặt phẳng, cạnh cứng → nặn thành khối vuông → không lăn đi → cá heo (tập sau) → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Giọng thật đã có (vieneu-mac, Xuân Vĩnh +2,5 nửa cung, tempo 1.07, 4 lượt mỗi câu, chọn lượt nhấn nhá nhất bằng --lively 1.0). Chỉ nghe lời vẫn hiểu mạch: hai sự thật lạ, câu hỏi chính, hai giả thuyết bị loại, hai manh mối, ví dụ túi đất nặn, lợi ích, câu cuối vòng về khối vuông. wombat đọc là om bát. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: 0 s khung 0 tương phản (wombat nâu, khối vuông lớn, rừng xanh đậm), chữ 'phân khối vuông!' 80 px, nhãn loạt, whoosh nhẹ, lời bắt đầu ngay khung 0 bằng câu khẳng định lạ (không mở bằng 'Vì sao', không bảo người xem làm gì); 3,1 s sự thật lạ thứ hai 'cả trăm viên'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 5 cảnh đúng kịch bản; mọi asset (7 cảnh, 5 sơ đồ, nút, Khỉ) đã vẽ thật và ghép đúng ô (/tmp/wb/c1.png, c2.png). |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 46,7 s, tốc độ trung vị 4,55 âm tiết/giây. design lint SẠCH sau voice to-animatic. Timeline khoá ở công đoạn sau. |
