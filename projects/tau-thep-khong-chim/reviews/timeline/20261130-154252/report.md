# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-11-30T15:42:52+07:00 · **Chốt:** 2026-11-30T15:42:53+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:af90b82669b3` |
| `04_voice/voice_manifest.yaml` | `6aa5d11fec83a0fb` |
| `02_design/storyboard.yaml` | `bba8703bb131a5cc` |
| `01_script/script.yaml` | `4900354431c91d50` |
| `00_brief/brief.yaml` | `8eb8211dc2ae560c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 27 đoạn, 30 khung, 123 cue, 25 SFX; tổng 4010 khung = 133.667s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 47 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S06-03-a hiện 3.7 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với giọng thật (đầu đoạn trong timeline, mốc phụ đề ngắt theo lặng thật). Không cue nào vào muộn quá 0,5 giây so với từ khoá:<br>- 0 s ảnh bìa + whoosh; 1,00 s lời 'Thả một cây đinh thép' bắt đầu, đinh rơi + bubble trong câu.<br>- 3,93 s tàu trượt vào, 'hơn 200.000 tấn' bật trong cue 'nặng hơn hai trăm nghìn tấn'; lưới 500 máy bay + Khỉ ngạc nhiên trong cue 'bằng năm trăm chiếc máy bay… lại nổi bồng bềnh'.<br>- 11,5 s 'bí mật bên trong thân tàu'; ổ khoá Titanic + 'Titanic?' trong cue 'số phận của Titanic'.<br>- 16,7 s áp suất; 20,5 s 'đáy tàu sâu 16 m', '16 tấn/m²' bật ở 22,9 s, cuối câu 'mỗi mét vuông bị nước ép lên chừng mười sáu tấn' (đã lùi từ 22,2 s sau khi đối chiếu giọng thật); 25,1 s mũi tên trên/dưới, '= lực đẩy' trong cue 'Đó là lực đẩy.'.<br>- 30,3 s cân Ác-si-mét; 35,9 s tàu chìm dần → hai lực bằng nhau.<br>- 42,9 s khối nước, '195.000 m³'; 47,4 s lưới bể; 49,8 s khối thép, rơi trong cue 'nên chìm'; 55,9 s khoang không khí; 61,5 s câu chốt + Khỉ thích lắm.<br>- 65,2 s thuyền quan tài; 71,3 s vạch tải trọng, nước dâng trong cue 'Nước chạm vạch là phải dừng'; 77,4 s sức nổi dự trữ.<br>- 82,2 s khoang ngập; 87,5 s vách; khay đá bật 90,6 s ngay trước 'giống khay đá trong tủ lạnh' (đã lùi từ 90,0 s); 92,3 s khoang mũi; 97,2 s thuyền mành; 101 s 16 khoang → chúi trong cue 'Tảng băng làm thủng'; 106,3 s nước tràn vách, khay nghiêng trong cue 'như khay đá bị nghiêng'; 113,3 s công ước.<br>- 119,3 s giấy bạc chìm → thuyền + đồng xu; 125,1 s bình luận + Khỉ vui; 129,7 s màn kết + CTA. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh): không có gì cần giảm âm hay ghi giấy phép. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | breath_s: giữa câu liền mạch 0,6 s; 0,9 s sau các ý lớn S01-03 (bí mật + Titanic), S02-05 (tàu nổi), S03-05 (câu chốt), S04-03 (sức nổi dự trữ), S05-07 (công ước); 0,7 s trước câu kêu gọi; đuôi sau CTA 1,0 s. Phụ đề 123 cue, cắt đúng nhịp ngừng thật. Không ngắt giữa cụm: thêm vào luật 'nhiều lớp nước', 'cạnh hai mươi', 'gọi là', 'nhiều khoang', 'khoang kín nước', 'số phận của', 'gần một' (test mới test_split_lines_ship_compartment_phrases, 21 test timeline xanh). Tổng 133,7 s (4010 khung @ 30 fps) — giọng 116,0 s + nhịp thở + ảnh bìa + đuôi; dưới giới hạn 180 s của Shorts/Reels, trong ±25% đích 110 s của brief. |
