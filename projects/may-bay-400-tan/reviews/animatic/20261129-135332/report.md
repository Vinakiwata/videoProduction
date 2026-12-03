# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-29T13:53:32+07:00 · **Chốt:** 2026-11-29T13:53:34+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:919ca7753314` |
| `02_design/storyboard.yaml` | `75ee75c829ed3432` |
| `01_script/script.yaml` | `2b4501491f39f57a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 106.467s, tiếng 106.500s, lệch 0.033s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 106.467s, timing 106.500s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 106,5 s qua tờ khung (/tmp/mb2/am.png, các mốc 3–104 s), đối chiếu timing.yaml. 27 khung, 0,6–5,8 s mỗi khung. Mỗi khung dài (S04-02 5,8 s; S05-02 5,8 s; S04-03 5,6 s; S05-04 5,6 s; S06-02 5,6 s; S07-01 5,4 s) đều có 2–5 lượt vào hoặc chuyển động lặp; không đoạn > 4 s đứng yên. Không có 3 phần tử dồn liên tiếp dưới 0,5 s; riêng cặp mũi tên + nhãn cố ý vào cùng lúc. Timeline sẽ thêm nhịp thở và đuôi → khoảng 115–120 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được từ hình và nhãn:<br>- máy bay '400 tấn' cạnh khối 300 ô tô 'bằng hơn 300 ô tô' → máy bay bay lên 'Vì sao?' → mũi tên nâng có dấu hỏi = sức nặng 'cần 4 triệu N';<br>- ô tô với bàn tay → 'tay nghiêng, bị đẩy lên' → 'cánh cong, chếch lên' → dòng khí bẻ xuống;<br>- thuyền 'đẩy ra sau, tiến tới' → 'lực nâng';<br>- 'trên thấp, dưới cao' → 'hiểu lầm: gặp nhau ở mép sau?' → dấu X, 'khí trên tới mép sau trước' → 'chỉ chênh 7%' → '1 m² × 700 kg' → '7% × 525 m² = gần 4 triệu N' cân bằng → 'hai cách nhìn, một lực';<br>- 'Còn tốc độ?' → '30/90 km/h, nhanh x3, nâng x9' → 'lực nâng theo tốc độ²' → 'gần 300 km/h' → 'cánh tà';<br>- 'lực đẩy chưa tới 1/3' → 'động cơ chỉ đẩy tới' (mũi đẩy ngang, mũi nâng từ cánh) → 'Tốc độ + cánh = bay!' → kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | manifest.voice_source = estimate: kịch bản mới chưa có giọng (bộ giọng mới gửi sau cổng này). Đã xoá scratch_voice của bản 57 giây vì không khớp lời mới. Mục 'chỉ nghe' kiểm ở cổng voice; lời đã tự đủ nghĩa, mỗi câu nêu chủ thể. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s:<br>- 0 s: ảnh bìa (câu hỏi, máy bay ngóc mũi, Khỉ, whoosh);<br>- 1 s: chuyển sang đường băng, máy bay đứng;<br>- khoảng 3,7 s: '400 tấn' bật + khối 300 ô tô hiện cạnh máy bay + pop; ngay sau đó nhãn 'bằng hơn 300 ô tô';<br>- 6,4 s: máy bay ngóc mũi bay lên + 'Vì sao?'.<br>Câu móc là so sánh quy mô (nặng bằng hơn 300 ô tô) rồi nghịch lý 'Vậy mà nó vẫn bay được', theo cách đặt vấn đề của video mẫu chủ dự án gửi. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch theo dàn ý chủ dự án (so sánh ô tô, chênh áp + định luật III, hiểu lầm mép sau, vì sao cần tốc độ, cánh tà) đã thành hình. Mọi asset đã vẽ thử bằng SVG và ghép đúng ô, gồm 4 hình mới (khối ô tô, đường hiểu lầm, dấu X, chấm thực tế). Việc còn lại là tinh chỉnh vẽ ở Tool 06. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết ở 4,32 âm tiết/giây (hiệu chỉnh trên giọng thật của chính video này, bản 57 giây), chưa có giọng nháp cho lời mới. Rủi ro: tốc độ thật lệch ±10% làm lệch điểm vào. Xử lý: nhận bộ giọng → voice to-animatic → dựng lại animatic và duyệt lại cổng này. |
