# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-29T13:41:02+07:00 · **Chốt:** 2026-11-29T13:41:04+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:45b11c2bc447` |
| `02_design/storyboard.yaml` | `eeaeac0c059b1e31` |
| `01_script/script.yaml` | `5954125d55ebb15c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 98.467s, tiếng 98.500s, lệch 0.033s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 98.467s, timing 98.500s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 98,5 s qua tờ khung mỗi 3 s (/tmp/anm2/sheet.png), đối chiếu timing.yaml. 26 khung, 0,6–5,8 s mỗi khung. Mỗi khung dài (S05-02 5,8 s; S05-04 5,6 s; S02-03 5,4 s; S07-01 5,4 s) đều có 2–4 lượt vào hoặc camera tiến; không đoạn > 4 s đứng yên. Không có 3 phần tử dồn liên tiếp dưới 0,5 s; riêng cặp mũi tên + nhãn 'lực nâng' và cặp nhãn 'sức nặng/lực đẩy' cố ý vào cùng lúc. Timeline sẽ thêm nhịp thở và đuôi → ~113 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được từ hình và nhãn: - đá rơi / máy bay '400 tấn' bay lên 'Vì sao?' → mũi tên nâng có dấu hỏi = sức nặng 'cần 4 triệu N'; - ô tô với bàn tay → bàn tay 'tay nghiêng, bị đẩy lên' → mặt cắt cánh 'cánh cong, chếch lên' → dòng khí bẻ xuống; - thuyền 'đẩy ra sau, tiến tới' → 'lực nâng'; - 'trên thấp, dưới cao' → cột 'chỉ chênh 7%' → máy bay nhìn trên '1 m² × 700 kg' → '7% × 525 m² = gần 4 triệu N' cân bằng → 'hai cách nhìn, một lực'; - 'Còn tốc độ?' → '30/90 km/h, nhanh x3, nâng x9' → đồ thị 'lực nâng theo tốc độ²' → 'gần 300 km/h' → 'cánh tà'; - 'lực đẩy chưa tới 1/3' → 'động cơ chỉ đẩy tới' → 'nâng hơn 3 lần đẩy' → 'Tốc độ + cánh = bay!' → kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | manifest.voice_source = estimate: kịch bản mới chưa có giọng (bộ giọng mới gửi sau cổng này). Đã xoá scratch_voice của bản 57 giây vì không khớp lời mới. Mục 'chỉ nghe' kiểm ở cổng voice; lời đã tự đủ nghĩa, mỗi câu nêu chủ thể. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: - 0 s: ảnh bìa (câu hỏi, máy bay ngóc mũi, Khỉ, whoosh); - 1 s: chuyển sang đường băng, máy bay đứng yên; - 1,4 s: hòn đá rơi xuống đất + tiếng pop nhẹ; - 3 s: cắt, số '400 tấn' bật lên; - 4,2 s: máy bay đứng biến mất, máy bay ngóc mũi bay lên. 5 thay đổi trong 5 giây. Câu móc là đối lập 'Thả một hòn đá, nó rơi ngay… Vậy mà… bốn trăm tấn lại bay được'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 bước theo góp ý chủ dự án đã thành hình. Mọi asset đã vẽ thử bằng SVG và ghép đúng ô, đã sửa ở bản thử: bàn tay vẽ lại kiểu găng có ngón, cánh tà to và tô vàng, máy bay ở bài toán lực phóng to. Việc còn lại là tinh chỉnh vẽ ở Tool 06. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết ở 4,32 âm tiết/giây (hiệu chỉnh trên giọng thật của chính video này, bản 57 giây), chưa có giọng nháp cho lời mới. Rủi ro: tốc độ thật lệch ±10% làm lệch điểm vào. Xử lý: nhận bộ giọng → voice to-animatic → dựng lại animatic và duyệt lại cổng này. |
