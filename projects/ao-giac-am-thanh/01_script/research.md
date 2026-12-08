# Nghiên cứu — Não bạn sẽ nghe thấy một câu không hề có thật

Tra ngày 08/12/2026. Mỗi khẳng định → nguồn → ý trong nguồn (diễn đạt lại).

| Khẳng định trong lời | Nguồn | Ý trong nguồn |
|---|---|---|
| Não có thể nghe ra chữ/câu không có trong âm thanh | SRC6 Deutsch (UC San Diego) | Với âm lời nói mơ hồ, người nghe nghe ra những từ và cụm từ không hề có, thường theo điều đang nghĩ trong đầu. |
| Đọc chữ trước, nghe lại giọng nhiễu thì nghe rõ hơn hẳn | SRC1 Sohoglu và cộng sự 2012 (J Neurosci); SRC3 MRC CBU Cambridge | Đọc chữ khớp trước khi nghe từ bị làm nhiễu (noise-vocoded) thì người nghe thấy nó rõ hơn; phụ đề tạo ảo giác lời nói rõ hơn thật. |
| Âm thanh vẫn y nguyên | Thiết kế video | Ba lượt nghe phát cùng một đoạn âm (cùng tệp, cùng hạt giống ồn). |
| Đọc câu khác thì có thể nghe ra chữ không có | SRC2 Sohoglu và cộng sự 2014 (JEP:HPP); SRC6 | Ảnh hưởng của chữ đọc trước đến từ tương ứng về âm (âm đọc gần giống) chứ không cần đúng từ; não tạo ra từ không có. Lời nói thận trọng: 'Nếu bạn vừa nghe ra…'. |
| Đoạn âm bị xoá gần hết chi tiết, chỉ còn nhịp và độ to | SRC4 Shannon 1995 (Science); SRC5 MRC CBU | Giọng nhiễu: chia giọng thành vài dải tần, lấy đường bao độ to từng dải, dùng nó điều khiển tiếng ồn cùng dải — mất chi tiết âm sắc và cao độ, còn nhịp. |
| Não đoán và lấp chữ vừa đọc vào chỗ trống | SRC1; SRC3 | Kiến thức có trước (chữ vừa đọc) được não kết hợp từ sớm để diễn giải âm nhiễu — xử lý từ trên xuống. |

Đoạn âm của video: tạo bằng code (vp/sfx.py, công thức 'vocoded', 3 dải log 100–6000 Hz, đường bao lọc thấp 30 Hz) từ câu 'Hôm nay trời đẹp quá' (S03-05) của chính giọng đọc video — không dùng bản ghi của các nghiên cứu.
