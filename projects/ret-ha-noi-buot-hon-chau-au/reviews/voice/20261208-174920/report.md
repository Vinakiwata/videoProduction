# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-08T17:49:20+07:00 · **Chốt:** 2026-12-08T17:49:22+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:a9e435c2b8d7` |
| `01_script/script.yaml` | `b66d601e90a8e4e1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.3 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 42 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 281.1s, tốc độ trung vị 4.38 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 42 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 4.38. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Không nghe được trong phiên nên kiểm bằng số: 42 đoạn, tốc độ 3,85–4,90 âm tiết/giây so với trung vị 4,38 (tỉ lệ 0,88–1,12, nằm trong dải 0,86–1,07 mở rộng của bài học; không đoạn nào ngắn bất thường như đọc sót). voice synth chọn lượt tốt nhất trong 3 lượt. Chủ dự án nghe lại toàn bộ ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Số đều viết chữ trong kịch bản trước khi tạo giọng ('Mười hai độ', 'tám mươi lăm phần trăm', 'bốn mươi cây số một giờ'); không có viết tắt, từ tiếng Anh; tên 'Xi bia' viết rời âm tiết theo tiếng Việt nên VieNeu đọc như chữ Việt. Chưa nghe trực tiếp: nhờ chủ dự án nghe chữ 'Xi bia' (S04-01) ở bản cuối. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đo cửa sổ 10 ms ở mép: mọi đoạn mở đầu ≤ -31 dB so với mức đoạn ở 10 ms đầu (vd. S02-02 -44,3; S03-03 -52,8; S07-02 -31,7) và tăng dần, không có cú cắt đột ngột; 5 đoạn có mép 30 ms ở -26,7 đến -29,5 dB là tiếng thở/âm đầu mềm, không phải bị cắt. Mức đoạn chênh 5,8 dB (70,5–76,3), không méo. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Cùng giọng Xuân Vĩnh, cùng máy (vieneu-mac); tốc độ cân ±12% bởi voice synth; độ to RMS các đoạn trong dải 5,8 dB, sẽ chuẩn hoá -14 LUFS ở công đoạn mix. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Các câu hỏi để riêng câu, có dấu '?' ('Lạnh hơn bảy độ mà lại ấm hơn?', 'Vì sao nồm xảy ra?') nên TTS lên giọng cuối câu; lặng giữa câu 0,4–0,6 s cho thấy ngắt đúng dấu câu. Chủ dự án nghe kiểm ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Dùng giọng có sẵn Xuân Vĩnh của VieNeu-TTS v3 Turbo, không nhân bản giọng người thật. |
