# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** diem-mu
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-03T08:03:54+07:00 · **Chốt:** 2026-12-03T08:03:55+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:f0bf2da4c968` |
| `04_voice/voice_manifest.yaml` | `91bf4a1bc7a100ef` |
| `02_design/storyboard.yaml` | `5abd22c1ed9ebacb` |
| `01_script/script.yaml` | `edd13926d45af110` |
| `00_brief/brief.yaml` | `3cc80b977295c98e` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 26 đoạn, 26 khung, 71 cue, 12 SFX; tổng 3426 khung = 114.2s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 41 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S06-03-a hiện 3.7 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng cue (khung) với giọng thật từng đoạn, ước vị trí từ khoá theo âm tiết trên thời lượng đo được: không cue nào vào muộn hơn từ khoá > 0,5 s. Đúng lúc: kính lúp soi mắt S01-01 1,2 s ('một chỗ hoàn toàn không nhìn thấy' khoảng 1,4 s); vòng khoanh điểm mù S02-04 1,63 s và chữ 1,1 s ('không có một tế bào bắt sáng' khoảng 3 s, vào sớm); chín Mặt Trăng S03-01 1,17 s ('vùng mù ấy đủ rộng' khoảng 1,2 s) + Khỉ ngạc nhiên 1,87 s; tia phủ S03-03 2,4 s ('Chỗ mắt này không thấy' khoảng 3,3 s, vào sớm); cây cọ S03-04 1,7 s và mảng tối mờ đi 2,4 s ('não vẫn tô kín' khoảng 2,3 s); chấm tròn mờ đi S04-04 1,4–2,0 s trong câu 'Ở một khoảng cách nào đó, chấm tròn…'; cọ nhỏ S04-05 0,83 s; mẩu giấy phải biến mất S05-02 3,43 s ('một mẩu giấy biến mất' khoảng 3,6 s); thẻ bạch tuộc S05-04 2,1 s ('nối dây thần kinh từ phía sau' khoảng 2,0 s); khung tranh S06-01 1,07 s và chữ 1,6 s ('bức tranh não vẽ lại' khoảng 2,6 s); bình luận 1,67 s, Khỉ vui 1,97 s ('Bình luận cho Khỉ' khoảng 2,1 s); nút THEO DÕI 0,9 s. Phép thử: gợi ý điện thoại hiện ở S04-01 (khoảng 62,7 s, sau Nhắm mắt trái lại); tấm thử đứng yên từ 61,3 s tới 76 s, khoảng lặng 3 s (69,1–72,1 s) không có cue hay SFX nào. 12 SFX gắn đúng lượt bật của phần tử. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 12 SFX tự tổng hợp. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,4 (giảm từ 0,45 của video trước theo bài học QC: 24 đoạn ngắn thì lặng chèn cộng dồn làm chậm), breath_scene_s 0,8 (giữa cảnh), question_extra_s 0,1 (sau câu hỏi), tail_s 1,0. Tổng 114,2 s (3426 khung) trên giọng 102,3 s; lặng chèn 11,9 s gồm 1 s ảnh bìa, 3 s khoảng lặng phép thử và 1 s đuôi. Ngừng trong câu giữ nguyên theo giọng (0,32–0,54 s ở dấu phẩy/chấm/hỏi). Không chỗ hẫng: khoảng lặng dài nhất ngoài phép thử 0,9 s giữa cảnh có crossfade; không chỗ dồn. Phụ đề 41 cue đọc lại hết, đã thêm 3 cặp không ngắt (một phẩy năm, đường nét, chín Mặt Trăng) kèm test. |
