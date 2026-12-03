# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-11-30T15:44:54+07:00 · **Chốt:** 2026-11-30T15:44:56+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:95740a8618d1` |
| `00_brief/brief.yaml` | `8eb8211dc2ae560c` |
| `05_timeline/timeline.yaml` | `5f056df38802dca7` |
| `02_design/storyboard.yaml` | `bba8703bb131a5cc` |
| `06_animation/assets.yaml` | `d24f7ce0aab3b1b6` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 30 khung hình, 4010 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 45 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 134 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 134 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 134 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 38 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (134 khung mốc, chụp hai lượt xuôi rồi ngược, không lệch) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard.<br>- S01: ảnh bìa đủ từ khung 0; cốc nước + đinh chìm; tàu trên biển 'hơn 200.000 tấn' → lưới 500 máy bay + Khỉ; thân tàu bí ẩn trên mặt cắt biển + tàu Titanic có ổ khoá.<br>- S02: mũi tên áp suất to dần; thước 16 m + lực đẩy + '16 tấn/m²'; mũi tên trên/dưới + '= lực đẩy'; cân Ác-si-mét; tàu hạ dần → hai lực bằng nhau.<br>- S03: khối nước 195.000 m³ → lưới 78 bể; khối thép chìm cạnh tàu nổi; khoang không khí; câu chốt + Khỉ thích lắm.<br>- S04: thuyền quan tài sóng trùm; vạch tải trọng nước dâng; sức nổi dự trữ vàng.<br>- S05: tàu một khoang ngập; vách + khay đá; chỉ khoang mũi ngập; thuyền mành; tàu 16 khoang → chúi; nước tràn vách + khay nghiêng; công ước.<br>- S06: góc bếp, chậu, giấy bạc chìm → thuyền + 3 đồng xu; bình luận + Khỉ vui; màn kết. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 30 khung hình: crossfade 22, cut 8, đúng storyboard (timeline transition_in). Khung chuyển cảnh mờ dần sạch trong contact.png; các cut (S01-02-a→b cùng biển và tàu, S02-02→S02-03 cùng mặt cắt ngang, S02-05-a→b, S03-01→S03-02 nối dòng '78 bể bơi Olympic', S05-02→S05-03 cùng mặt cắt dọc, S05-05→S05-06 cùng tàu 16 khoang, S06-01-a→b cùng chậu) giữ nguyên nền và đối tượng chung, chỉ thêm lớp; không giật, không khung kẹt hai cảnh. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026, 'chỉ hỏi tôi 2 lúc') và sẽ xem bản cuối. Người duyệt chấm bằng cách đối chiếu khung mốc với giọng thật (timeline + phụ đề ngắt theo lặng thật): lưới máy bay 9,4 s trong cue 'bằng năm trăm chiếc máy bay'; ổ khoá Titanic 13,6 s trong cue 'số phận của Titanic'; '16 tấn/m²' 22,9 s ở cuối câu 'chừng mười sáu tấn'; '= lực đẩy' 27,8 s trong cue 'Đó là lực đẩy.'; khối thép rơi 53,7 s trong cue 'chiếm quá ít nước, nên chìm'; nước dâng tới vạch 74,0 s trong cue 'Nước chạm vạch là phải dừng'; khay đá 90,6 s ngay trước 'giống khay đá'; tàu chúi 103,9 s trong cue 'Tảng băng làm thủng'; khay nghiêng 110,9 s trong cue 'như khay đá bị nghiêng'; Khỉ vui 127,5 s đúng 'Bình luận cho Khỉ biết nhé!'. Chuyển động khớp lời ở mọi mốc đã đối chiếu. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: dấu tiếng Việt đủ ('bí mật bên trong thân tàu', 'càng sâu, nước ép càng mạnh', 'đáy bị đẩy lên mạnh hơn', '“tàu quan tài”', 'sức nổi dự trữ', 'vách kín nước = khay đá', 'nước tràn qua đỉnh vách', 'công ước an toàn trên biển, 1914'…), ký hiệu ³, ², '/', dấu ngoặc kép cong hiển thị đúng font; không ô vuông thiếu chữ; console không lỗi (errors rỗng). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên ở S01-02 (500 máy bay mà vẫn nổi), thích lắm ở S03-05 (câu chốt), vui ở S06-02 (mời bình luận); ảnh bìa không tính. Màn kết có logo Khỉ Khám Phá. PNG giữ tỉ lệ, không phóng quá cỡ (≤ 281/512 px, logo 540/1024 px). Khỉ ở góc phải dưới, không che tàu hay chậu, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907 và trắng trên tấm nền xanh đậm). |
