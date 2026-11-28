# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** vi-sao-nuoc-bien-man
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-11-29T00:56:02+07:00 · **Chốt:** 2026-11-29T00:56:03+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:32b8abeb2723` |
| `04_voice/voice_manifest.yaml` | `5bfe288062038fcb` |
| `02_design/storyboard.yaml` | `7fe850403bf13562` |
| `01_script/script.yaml` | `3ecc4bd05a9504e9` |
| `00_brief/brief.yaml` | `33b4d67040dac068` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 14 đoạn, 19 khung, 80 cue, 6 SFX; tổng 1656 khung = 55.2s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 20 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S05-02-a hiện 3.9 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Timeline khoá theo giọng thật lời văn nghiêm túc: 1656 khung = 55,2 giây, 19 khung hình, 80 cue (29/11: thêm cue nhãn AI S05-02-a/e5 vào ở khung 1539 = 51,30 giây, hiện tới hết video), 6 SFX (28/11 22:55: thêm thumbnail S01-00-a 30 khung ở đầu, câu kết mới ngắn hơn 6 khung; mọi mốc dời +30 khung, độ lệch hình–lời giữ nguyên, số khung dưới đây đã cộng 30) (màn kết S05-02-a bớt chuông và Khỉ thứ hai nên giảm 4 cue so với 83 trước đó). Dựng lại sau khi đổi sang storyboard dọc 9:16: so với bản ngang, mọi start/end khung hình, các cue còn lại và rãnh giọng trùng khớp; chỉ khác camera S01-01-a pan_right → pan_down (lia theo dòng sông chảy xuống). Đã đối chiếu 12 mốc với vị trí từ khoá trong lời (ước theo tỉ lệ âm tiết trong đoạn):<br>- Khỉ thắc mắc (khung 140) so với "từ đâu mà có": sớm 0,23 giây.<br>- Nhãn "axit nhẹ": lần dựng đầu sớm 2,1 giây; đã lùi trong storyboard (0,56 → 0,68), giờ ở khung 325, sớm 1,4 giây. Chưa lùi thêm được vì DSN-A07 cần nhãn hiện ≥ 1,6 giây; trước đây các nhãn vào sớm 1,3–1,5 giây đã được chấp nhận vì cần thời gian đọc.<br>- Nhãn "muối": sớm 1,1 giây. "rất ít muối": sớm 0,5 giây. "nước ngọt mới": sớm 0,8 giây. "Muối dồn về biển": sớm 1,2 giây so với "tất cả các dòng sông", nhưng hiện cùng lúc câu "Còn biển nhận muối" bắt đầu.<br>- "Nước bay đi, muối ở lại": muộn 0,13 giây so với "muối không bốc hơi"; Khỉ ngạc nhiên muộn 0,5 giây.<br>- "hàng triệu năm" (gõ chữ): sớm 0,9 giây; Khỉ ôm Trái Đất sớm 0,17 giây.<br>- "Nguồn thêm: đáy biển": đúng lúc "núi lửa". Khoáng chất bay lên: sớm 0,4 giây so với "khoáng chất".<br>Các nhãn vào sớm khoảng 1 giây là có chủ ý để kịp đọc. Không cue nào muộn hơn lời quá 0,5 giây.<br>SFX: pop khi Khỉ thắc mắc hiện; lách tách khi hạt muối bong khỏi đá; róc rách khi muối trôi; pop nhẹ khi mây hiện; whoosh khi mây trôi đi; click khi nút đăng ký hiện — đều đúng hành động. Cập nhật 28/11/2026 23:50: thêm đuôi 1 giây sau lời cuối (tham số --tail, chủ dự án chọn) → 1656 khung = 55,2 giây; so với bản trước chỉ khung hình S05-02-a kéo dài 1626 → 1656, giọng, cue, SFX trùng khớp. Cập nhật 29/11 00:05: phụ đề chia lại (Tool 05 sửa: ngắt sau dấu câu, không để đuôi mồ côi như 'li / ti', ranh giới kéo về khoảng lặng thật của giọng): 20 dòng, 9/10 ranh giới trong đoạn nằm đúng chỗ ngắt hơi đo được, chỗ còn lại (43,33 giây, câu liền không dấu) cách khoảng lặng gần nhất 0,14 giây. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Rãnh music rỗng: công đoạn này chưa dùng nhạc nền. Nhạc (có giấy phép, ducking) sẽ được chọn và kiểm ở Tool mix (09). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath 0,6 giây (cùng cảnh), breath_scene 0,9 giây, question_extra 0,1 giây. Ngắt giữa câu trong đoạn 0,45 giây (câu hỏi 0,55). 6 chỗ ngắt đoạn: S02-01, S03-01, S04-03, S05-01 = 0,6 giây; S03-02, S04-04 = 0,9 giây (sang cảnh). Đúng các giá trị chủ dự án đã nghe và xác nhận "ổn" ở giong_ban_3_toan_bai.mp3 (28/11). tail 1,0 giây sau lời cuối (thêm 28/11 23:50, chủ dự án chọn) để màn kết đọng lại và chữ cuối không bị fade. |
