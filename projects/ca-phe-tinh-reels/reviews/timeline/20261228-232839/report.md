# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** ca-phe-tinh-reels
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-28T23:28:39+07:00 · **Chốt:** 2026-12-28T23:28:39+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:cd18edd142f1` |
| `04_voice/voice_manifest.yaml` | `eb6308ab95181d5b` |
| `02_design/storyboard.yaml` | `16153f847cd7851d` |
| `01_script/script.yaml` | `45f93feacc718a16` |
| `00_brief/brief.yaml` | `9937c514168f8759` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 20 đoạn, 20 khung, 23 cue, 3 SFX; tổng 2189 khung = 72.967s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 25 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | SFX và hình khớp lời: pop khung 0 cùng ly phin nhỏ giọt và chữ '2 calo'; pop 66,2 s khi nhãn tập sau hiện; pop 70,33 s khi nút theo dõi hiện trong câu CTA. Khung đổi đúng lời theo phụ đề: cân chuối 3,3 s 'Một quả chuối'; hai người 5,27 s 'Vậy mà uống cà phê xong'; dấu hỏi 9,07 s 'Không có năng lượng'; lời nhắn 12,6 s 'Buồn ngủ không phải'; não 15,7 s 'Cả ngày bạn thức'; ổ khoá 19,17 s 'Mỗi phân tử như một chiếc chìa khoá'; ổ sáng 22,77 s 'Chìa cắm càng nhiều'; hai chìa 26,97 s 'Caffeine trong cà phê'; chìa giả 29,97 s 'Nó chen vào'; bị chặn 32,4 s 'Ổ bị chiếm chỗ'; tóm lại 36,1 s; ngủ 15 phút 40,5 s 'Lạ hơn nữa'; dọn chìa 45,83 s 'Có thể vì'; hàng chờ 50,1 s 'Nhưng chìa adenosine'; nửa ngày 56,3 s; lịch 60,37 s 'Nên nếu hay khó ngủ'; tập sau 66,2 s; kết 69,93 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (music rỗng) theo quyết định chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Theo nhịp chuẩn của loạt: breath 0,35 s giữa câu, 1,1 s khi đổi cảnh, đuôi 1,0 s, khoảng lặng S05-03 0,6 s. Tổng 72,97 s (2189 khung, bản Reels), dài hơn mục tiêu 60 s 22% do giọng thật chậm hơn (4,6 âm tiết/giây) và 19 đoạn lời; giữ nguyên theo quyết định chủ dự án 28/12/2026 (độ dài do nội dung quyết định, không cắt để làm đẹp chỉ số), vẫn dưới giới hạn Shorts 3 phút. Phụ đề 23 cue ngắt theo cụm (bổ sung 'gần', 'hình', 'một' vào từ không đứng cuối dòng: 'Ly cà phê đen này \| gần như không có năng lượng:'). |
