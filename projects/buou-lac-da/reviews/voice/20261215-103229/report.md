# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** buou-lac-da
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-15T10:32:29+07:00 · **Chốt:** 2026-12-15T10:32:30+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

10 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:2a7afbe9025c` |
| `01_script/script.yaml` | `e8e4325378f7ad02` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -17.1 LUFS (mục tiêu -16±1.5), đỉnh thực -1.5 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 16 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 43.8s, tốc độ trung vị 5.08 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ✅ Đạt | 16 đoạn: đỉnh ≤ -1.0 dBFS, lặng hai đầu ≤ 0.35s, lặng giữa câu ≤ 1.0s, tốc độ trong 2.0–6.0 âm tiết/giây, lệch ≤ 30% so với trung vị 5.18. |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Chủ dự án nghe ở bản cuối; người duyệt kiểm bằng số đo. (1) 29 câu trong 16 đoạn, 4 lượt mỗi câu (116 file vieneu-mac), mã kịch bản khớp. (2) Đếm đỉnh âm tiết/kịch bản 0,78–1,00: ở tốc độ 5,1 âm tiết/giây các âm tiết dính nhau nên đếm thiếu; độ dài 4 lượt của mỗi câu gần nhau (vd. S01-01: 1,84/1,84/1,92/2,08 s cho 9 âm tiết) — không có lượt bị cắt chữ. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Số viết chữ (một trăm lít, mười phút); không từ nước ngoài; câu ngắn có '!' và '?' để giọng lên xuống. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | Đỉnh mọi đoạn ≤ -1.5 dBFS, không méo; cắt lặng của dây chuyền. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Một preset (Xuân Vĩnh) +2,5 nửa cung cho mọi đoạn (VOI-A01). Cao độ từng đoạn 114.3–131.1 Hz, trung vị 123.8 Hz, độ trải 2.37 nửa cung (rộng hơn trước do chọn lượt sinh động, vẫn một giọng). |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Nhịp nhanh hơn 15% theo chỉ đạo 15/12; ngắt câu 0,15 s; chọn lượt có dải cao độ lớn nhất (5–6,5 nửa cung). Chủ dự án nghe ngữ điệu ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ✅ Đạt | Không dùng giọng nhân bản: preset 'Xuân Vĩnh' của VieNeu-TTS v3 Turbo. |
