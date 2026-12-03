# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** ban-trung-sao-hoa
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-01T14:57:10+07:00 · **Chốt:** 2026-12-01T14:57:11+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:1c0f79bedb3f` |
| `04_voice/voice_manifest.yaml` | `f01411dcf8c7ec6e` |
| `02_design/storyboard.yaml` | `ca8668a61d3baac7` |
| `01_script/script.yaml` | `c7484a1859560bd0` |
| `00_brief/brief.yaml` | `21a9c1bea669e9bb` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 26 đoạn, 26 khung, 80 cue, 11 SFX; tổng 3342 khung = 111.4s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 41 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S05-03-a hiện 3.7 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng cue với giọng thật từng đoạn, ước vị trí từ khoá theo âm tiết trên thời lượng đo được: không cue nào muộn hơn từ khoá > 0,5 s. Đúng lúc: '+ 3' S02-06 1,47 s đúng 'chừng ba ki lô mét' (khoảng 1,2–1,5 s); nửa elip S03-04 vẽ từ 2,13 s đúng sau 'Nhiều người nghĩ tàu bay thẳng.' + ngừng 0,52 s, khi bắt đầu 'Thật ra nó lượn'; dấu X S03-01 1,63 s trong 'chỗ Sao Hỏa đang đứng'; bóng mờ chỗ hẹn S03-02 0,93 s trong 'ngắm vào chỗ Sao Hỏa sẽ tới'; huy hiệu 1/2/3 lúc 0,10–0,13 s đúng 'Bí mật thứ…'; nút THEO DÕI 0,90 s. Vào sớm 0,5–1,5 s (người xem thấy trước, giọng xác nhận): Khỉ ngạc nhiên và 'làm sao bắn trúng?' S01-03 2,4 s trước câu hỏi (khoảng 3,9 s); mũi tên lực hút S03-05 1,9 s trước 'Lực hút' (khoảng 2,4 s); '203 ngày' S03-06 3,47 s; Sao Hỏa đuổi kịp S04-06 1,6 s trước 'chính Sao Hỏa' (khoảng 2,4 s); Khỉ thích lắm S04-05 3,07 s trước 'tám ki lô mét'. 11 SFX gắn đúng lượt bật của phần tử, không rơi giữa từ khoá. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 11 SFX tự tổng hợp. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,45 giữa hai câu, breath_scene_s 0,8 giữa cảnh, question_extra_s 0,1 sau câu hỏi (S01-03, S05-02), tail_s 1,0 — như video trước (bài học trong skill: video nhiều câu dùng 0,45/0,8). Tổng 111,4 s (giọng 97,7 s), sát mục tiêu 110 s. Ngừng trong câu giữ theo giọng (0,36–0,54 s ở dấu câu). Không chỗ hẫng (khoảng lặng dài nhất 0,9 s giữa cảnh có crossfade), không chỗ dồn. Phụ đề đọc lại cả 67 dòng: sửa 5 cụm ngắt xấu bằng NO_BREAK có test (test_split_lines_mars_trajectory_phrases): 'mỗi / giây', 'theo / dõi', 'uốn / cong', 'gần / ba mươi', 'từ / con số không'. |
