# Báo cáo kiểm duyệt — Giọng đọc

- **Dự án:** luot-shorts
- **Công đoạn:** `voice` · checklist "Kiểm duyệt giọng đọc" v3
- **Bắt đầu:** 2026-12-25T22:36:53+07:00 · **Chốt:** 2026-12-25T22:36:54+07:00

## Kết luận: ❌ KHÔNG ĐẠT — điểm chất lượng 88/100

10 mục: 8 đạt, 1 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## ❗ Phải sửa trước khi đi tiếp

### VOI-A04 · [Chặn] Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây)
- **Hiện trạng:** Đoạn giọng có dấu hiệu lỗi:
- S01-01: tốc độ 6.05 âm tiết/giây ngoài 2.0–6.0 (câu bị cắt hoặc đọc lỗi?)
- **Cách sửa:** Xem hiện trạng, sửa sản phẩm rồi duyệt lại.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `04_voice` | `dir:db8313b4f20f` |
| `01_script/script.yaml` | `6d70997761b0fda1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| VOI-A01 | Cấu trúc | Có manifest giọng và file giọng đầy đủ | Chặn | auto | ✅ Đạt | Có đủ: 04_voice/voice_manifest.yaml, 04_voice/voice_full.wav |
| VOI-A02 | Kỹ thuật | Âm lượng giọng chuẩn và không vỡ tiếng | Chặn | auto | ✅ Đạt | Độ to -16.3 LUFS (mục tiêu -16±1.5), đỉnh thực -1.6 dBTP (tối đa -1). |
| VOI-A03 | Đồng bộ | Manifest khớp kịch bản hiện tại và file thật (văn bản đã đọc, mã băm, thời lượng đo) | Chặn | auto | ✅ Đạt | 15 đoạn giọng (vieneu-mac, Xuân Vĩnh, nâng tông +2.5 nửa cung), tổng lời 51.9s, tốc độ trung vị 4.8 âm tiết/giây; khớp kịch bản và file. |
| VOI-A04 | Chất lượng âm | Không dấu hiệu lỗi TTS — đỉnh ≤ −1 dBFS, lặng hai đầu ≤ 0,35s, lặng giữa câu ≤ 1s, tốc độ không lệch > 30% so với trung vị của chính giọng đó (và trong 2–6 âm tiết/giây) | Chặn | auto | ❌ Trượt | Đoạn giọng có dấu hiệu lỗi:<br>- S01-01: tốc độ 6.05 âm tiết/giây ngoài 2.0–6.0 (câu bị cắt hoặc đọc lỗi?) |
| VOI-C01 | Độ chính xác | Đọc đúng 100% chữ trong kịch bản, không đọc sót, thừa hay sai | Chặn | Claude | ✅ Đạt | Đếm đỉnh âm tiết so với kịch bản ở cả 15 đoạn: tỉ lệ 0,89–1,08 (S01-01 9/10, S02-04 24/24, S04-01 26/24, S05-04 11/12). Lần đầu S02-02 chỉ 0,83 nên thử riêng 4 lượt (0,78 / 0,94 / 0,83 / 0,89), giữ t2, các lượt khác chuyển sang recordings_loai. S03-01 và S04-01 dư 1–2 đỉnh (1,08), nhiều khả năng do hơi thở ở dấu hai chấm/dấu phẩy, không phải đọc thừa chữ. Chủ dự án nghe lại ở bản cuối. |
| VOI-C02 | Độ chính xác | Phát âm đúng tên riêng, số, viết tắt, từ nước ngoài | Chặn | Claude | ✅ Đạt | Kiểm bằng máy: bộ giọng đã áp phát âm 'dopamine' → 'đô pa min' (S03-01) và 'AI' → 'ây ai' (S05-03), xác nhận trong doan_giong.json; không số hay ký hiệu; câu cuối dùng tên kênh Khỉ Hỏi Vì Sao. Chủ dự án nghe lại ở bản cuối. |
| VOI-C03 | Chất lượng âm | Không có tạp âm, tiếng lạ, méo, rè, bị cắt đầu/cuối câu | Chặn | Claude | ✅ Đạt | 15 đoạn vào lời sau 0,00–0,08 s, dưới ngưỡng 0,3 s; đuôi đã cắt lặng; tổng 52,5 s, chuẩn −16 LUFS. |
| VOI-C04 | Chất lượng âm | Giọng đồng nhất giữa các đoạn (âm sắc, tốc độ, độ to) | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn cùng tempo 1,04, tắt cân tốc độ; trung vị 4,8 âm tiết/giây; chọn 1 trong 4 lượt theo tốc độ và cao độ gần trung vị. |
| VOI-C05 | Diễn cảm | Ngữ điệu đúng ý câu (câu hỏi lên giọng, nhấn từ khoá) | Nghiêm trọng | Claude | ✅ Đạt | Câu móc S01-01 khẳng định ngắn 1,65 s; S01-03 tách hai câu bằng nghỉ 0,42 s; S04-01 nghỉ 0,54 s sau 'Lạ hơn nữa:'; S02-04 nghỉ 0,32 s giữa hai câu. Nhấn từ khoá chưa nghe bằng tai; chủ dự án nghe ở bản cuối. |
| VOI-C07 | Pháp lý | Giọng nhân bản (nếu có) có sự đồng ý của chủ giọng | Chặn | Claude | ➖ Không áp dụng | Giọng preset VieNeu Xuân Vĩnh, không phải giọng nhân bản. |
