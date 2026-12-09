# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** gau-nuoc-vu-tru
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-09T22:43:13+07:00 · **Chốt:** 2026-12-09T22:43:15+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:55933942f436` |
| `04_voice/voice_manifest.yaml` | `c6704454d30c6e08` |
| `02_design/storyboard.yaml` | `7aa7fb5baeebe931` |
| `01_script/script.yaml` | `2e1f17ebec6adda4` |
| `00_brief/brief.yaml` | `e9bc4e5a9195300f` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 13 đoạn, 13 khung, 22 cue, 5 SFX; tổng 1196 khung = 39.867s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 16 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng khung hình với giọng thật từng đoạn: không khung nào vào muộn hơn từ khoá > 0,5 s. Khung móc: gấu nước giữa vũ trụ, chữ móc và nhãn loạt hiện sẵn ở khung 0, lời vào từ đầu (0–1,7 s). Hạt cát 2,0 s cùng 'bé hơn hạt cát'; kính lúp 4,8 s cùng 'chưa tới một milimét'; sân rêu 8,5 s, Khỉ ngạc nhiên 9,3 s; móc giữa bài 'sống sao được?' 11,5 s, Khỉ thắc mắc 11,6 s; tàu vũ trụ 13,9 s cùng 'năm 2007'; khay chân không 17,9 s; nhỏ nước 20,7 s; co thành viên 24,3 s; đông đá 27,8 s; lời mời 30,7 s, Khỉ vui 31,7 s; tôm tít 34,3 s; màn kết 36,8 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Không dùng nhạc nền (music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 5 SFX tự tổng hợp (whoosh, 3 pop, click). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,3, breath_scene_s 0,6, question_extra 0, tail_s 1,0: tổng 39,87 s (1196 khung) trên giọng 34,3 s, trong khung 35–42 s; nhịp thở dài hơn video trước để móc giữa bài rơi vào 11,5 s. Đọc phụ đề: 22 cue, ngắt sau dấu câu; cue năm 2007 tách đúng chỗ phẩy, không mồ côi số. Chủ dự án nghe nhịp ở bản cuối. |
