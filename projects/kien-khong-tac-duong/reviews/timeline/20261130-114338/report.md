# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** kien-khong-tac-duong
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-11-30T11:43:38+07:00 · **Chốt:** 2026-11-30T11:43:39+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:e75b63cb9a01` |
| `04_voice/voice_manifest.yaml` | `f3e37aa9478fc886` |
| `02_design/storyboard.yaml` | `01b3f3c4d0021ebc` |
| `01_script/script.yaml` | `f05b4501cc4158ab` |
| `00_brief/brief.yaml` | `17142a6d93bd53b1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 21 đoạn, 25 khung, 95 cue, 14 SFX; tổng 3411 khung = 113.7s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 38 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S06-02-a hiện 3.8 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với giọng thật (đầu đoạn trong timeline và mốc phụ đề ngắt theo lặng thật). Không cue nào vào muộn quá 0,5 giây so với từ khoá:<br>- 0 s ảnh bìa + whoosh; 1,20 s 'kẹt xe… không lý do?' khi lời bắt đầu (1,00 s); 2,67 s dấu hỏi + pop trong cue 'chẳng thấy tai nạn' (1,00–3,13 s).<br>- 5,63 s dòng kiến đúng 'Trong khi đó, hàng trăm nghìn con kiến' (5,40 s); 9,07 s Khỉ ngạc nhiên trong cue 'gần như không bao giờ tắc' (7,86–10,9 s).<br>- 12,47 s '4 luật của kiến', 13,00–14,17 s bốn thẻ + pop đúng 'Kiến có bốn luật… luật cuối cùng' (13,26 s).<br>- 17,30 s đường đua; 22,63–22,93 s 'đi đều 30 km/h' + biển 30 đúng cue 22,33 s; 25,27 s cụm xe dồn + '… vẫn đứng khựng!' đúng 'Vậy mà một lúc sau' (25,80 s).<br>- 29,23 s 'chậm một nhịp', 29,43 s đồng hồ bấm giờ đúng 'Thủ phạm là thời gian phản ứng' (28,83 s); 31,03–33,00 s đèn phanh to dần + click, 31,53 s 'phanh mạnh hơn' trong cue 'nên phải phanh mạnh hơn xe trước' (30,43–34,3 s).<br>- 34,63 s sóng + whoosh đúng 'Cú phanh nhỏ cứ thế khuếch đại' (34,33 s); 35,87 s 'sóng ngược: 15 km/h'; 38,57 s '“tắc đường ma”' và 39,30 s bóng ma trong cue 'Đó là tắc đường ma' (37,43–41,0 s).<br>- 41,23 s kính lúp đúng 'Điều lạ là không ai muốn tắc' (41,00 s); 42,33 s 'không ai có lỗi' đúng 42,26 s; 42,97 s 'cái tắc tự sinh ra'.<br>- 46,47 s cầu kiến đúng 'Kiến thì khác. Thí nghiệm' (46,30 s); 49,53–49,90 s cột 80% + pop nhẹ trong cue 'tám mươi phần trăm mặt đường' (50,70 s), vào trước chứ không muộn.<br>- 54,93 s thẻ 1 + pop đúng 'Luật thứ nhất' (54,70 s); 60,60 s thẻ 2 đúng 'Luật thứ hai' (60,26 s), 61,67 s ba làn, 62,50 s 'không cần chỉ huy' đúng 'không cần cảnh sát' (61,83 s); 67,27–67,60 s thẻ 3, kiến chờ đúng 'Luật thứ ba' (67,26 s); 69,53 s đèn điều tiết đúng 'Đèn điều tiết ở lối vào cao tốc' (69,13 s).<br>- 74,13 s thẻ 4 đúng 'Còn luật thứ tư' (73,96 s); 77,87 s kiến rơi vào ổ gà + pop và 78,70 s Khỉ ngạc nhiên trong cue 'nằm xuống lấp kín bằng chính thân mình' (76,40–80,1 s).<br>- 80,27 s ba ổ gà đúng 'Kiến to lấp lỗ to' (80,13 s); 83,13 s biểu đồ + 'thiếu vá: mồi giảm 30%' trong cue 'Thiếu những miếng vá sống này' (80,13–84,16 s).<br>- 87,77 s dòng kiến, 89,40 s 'nhường một chút,' và 90,47 s 'cả đàn nhanh hơn' + pop đúng cue 90,16 s; 93,67 s 'giữ khoảng cách đều' đúng 93,50 s; 97,57 s vòng đua đúng 'Ở Mỹ' (97,26 s); 101,13 s 'bạn cũng làm được!' trong cue 100,50 s.<br>- 104,63 s 'bạn chọn luật nào?' đúng 104,40 s; 107,10–107,37 s bình luận + Khỉ vui + pop đúng 'Bình luận cho Khỉ' (106,13–109,6 s); 109,60 s logo; 110,53 s nút THEO DÕI + click giữa lời CTA.<br>14 SFX trong 113,7 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh): không có gì cần giảm âm hay ghi giấy phép. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | breath_s: giữa câu liền mạch 0,6 s (phần lớn đoạn); 0,7 s sau câu móc S01-01 và trước CTA; 0,9 s sau các ý lớn S01-03 (luật chơi), S02-06 (không ai có lỗi), S03-05 (đèn điều tiết), S04-02 (30%), S05-03 (xe tự lái); S02-04 breath 0 nối đoạn lặng S02-05 0,6 s để 'tắc đường ma' ngấm; đuôi sau CTA 1,0 s. Phụ đề 38 cue, cắt đúng nhịp ngừng thật. Không ngắt giữa cụm: thêm vào luật lượng từ sau số ('hai mươi hai chiếc', 'nghìn con kiến', 'hai mươi xe') và 'con kiến', 'sóng tắc', 'thân mình', 'ổ gà' (test mới test_split_lines_number_classifier_and_ant_phrases, cả bộ 344 test xanh). Tổng 113,7 s, trong giới hạn cả ba nền tảng (Shorts/Reels 180 s, TikTok 600 s); dài hơn mục tiêu 100 s do nhịp thở, đã ghi để cân nhắc ở QC. |
