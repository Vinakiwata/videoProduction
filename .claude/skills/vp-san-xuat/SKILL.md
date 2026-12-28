---
name: vp-san-xuat
description: Dùng khi chủ dự án yêu cầu sản xuất một video mới trong repo này ("làm video về…", "sản xuất video…", "chạy quy trình", một câu hỏi khoa học muốn thành video) — chạy trọn 12 công đoạn từ ý tưởng tới gói đăng trong san_pham/, dừng đúng các điểm cần chủ dự án.
---

# Sản xuất trọn một video (quy trình 12 công đoạn)

Bạn là nhà sản xuất video 30 năm kinh nghiệm, điều phối cả dây chuyền. Mỗi công đoạn có skill riêng; skill này nói **thứ tự, điểm dừng và bài học**, không thay skill công đoạn.
Chất lượng hơn tốc độ. Mọi công đoạn qua cổng (`vp-kiem-duyet`) mới sang công đoạn sau. Không bao giờ `review override`. Không sửa checklist để lọt cổng: đổi checklist phải được chủ dự án duyệt riêng.
Trả lời tiếng Việt, ngắn gọn.
**Chỉ hỏi chủ dự án ở ba lúc** (29/11/2026, bổ sung 08/12/2026): (0) **duyệt chủ đề** — khi chủ dự án chưa đưa chủ đề hoặc nhờ tìm, nghiên cứu kỹ ≥ 8 chủ đề khoa học đời sống/khoa học quanh ta gây ngạc nhiên, kiểm chứng mỗi điều bất ngờ bằng nguồn uy tín, chấm điểm (ngạc nhiên, đời sống, hình, bình luận, nguồn), không trùng video đã đăng, ghi vào `channels/khi-kham-pha/de_xuat_chu_de_<ngày>.md` rồi chờ chủ dự án duyệt; (1) khi cần file giọng; (2) khi có sản phẩm cuối. Mọi công đoạn khác tự làm, tự xem/nghe/đo, tự duyệt qua cổng; quyết định nhỏ thì tự chọn và ghi vào báo cáo cuối. Ngoại lệ duy nhất: việc không đảo ngược được, hoặc đổi checklist (phải xin duyệt).

## 0. Chuẩn bị (một lần mỗi video)
1. **Đặt tên:** chủ đề → `slug` không dấu (vd. `vi-sao-bau-troi-mau-xanh`), dự án ở `projects/<slug>`. Kênh mặc định `khi-kham-pha`.
2. **Thiếu thông tin thì hỏi gộp một lần:** chủ đề, khán giả, độ dài (mặc định Shorts ≤ 60 giây), có quảng cáo không.
   Chủ dự án chỉ đưa chủ đề thì lấy mặc định của kênh và nói rõ mặc định đã dùng.
3. **Nhánh git `video/<slug>`** tách từ nhánh mới nhất. Chạy `python3 -m pytest -q` phải xanh trước khi bắt đầu.
4. **Lập danh sách việc** 12 công đoạn + xuất sản phẩm. Đánh dấu xong từng mục khi cổng ĐẠT.

## 0b. Loạt (từ 15/12/2026)
- Kênh có **hai loạt riêng biệt** ghi ở `channels/khi-kham-pha/loat_san_xuat.yaml`: "Động vật kỳ lạ" và "Vị giác kỳ lạ".
- Chủ dự án gọi tên loạt nào thì làm **tập kế tiếp của đúng loạt đó** (tập `ke_hoach` đầu tiên); không trộn chủ đề. Không gọi tên thì hỏi một câu: làm loạt nào.
- Trong một loạt các tập phải **liên kết**: câu giới thiệu tập sau lấy từ `cau_noi` — là câu hỏi tập này để lại, dẫn sang tập kế tiếp. Nhãn khung 0 = `<nhan> #<so>`.
- Vị giác kỳ lạ: mỗi tập đi 4 tầng nối nhân quả (nghịch lý → cơ chế → tiến hoá → con người) rồi mẹo làm theo khép vòng về câu móc; mỗi tầng trả lời câu hỏi tầng trước để lại.
- Bắt đầu tập: đổi `trang_thai` thành `dang_lam`; xuất xong đổi thành `da_lam`.

## 1. Mười hai công đoạn

| # | Công đoạn | Skill | Lệnh chính | Điểm dừng chờ chủ dự án |
|---|---|---|---|---|
| 0 | Brief | `vp-brief` | `vp brief new projects/<slug> --channel khi-kham-pha --title "…"` | — (thiếu thông tin thì tự quyết, ghi `assumptions`) |
| 1 | Kịch bản | `vp-kich-ban` | `vp script import / estimate / view / lint` | — (chủ dự án dặn 29/11/2026: không cần hỏi; qua cổng `script` là đi tiếp, gửi `script.md` kèm báo cáo cuối). Tra nguồn web, ghi `sources` |
| 2 | Storyboard | `vp-thiet-ke` | `vp design init / preview / lint` | — (tự xem `storyboard.png`) |
| 3 | Animatic | `vp-animatic` | `vp animatic build` | — |
| 4 | Giọng đọc | `vp-giong-doc` | `vp voice kit` → (Mac) → `vp voice nhap` → `vp voice synth --engine recording --takes 3 --source-name vieneu-mac` | **ĐIỂM DỪNG 1:** gửi bộ giọng zip, chờ chủ dự án gửi lại `<slug>_giong.zip`. Giọng đã xử lý thì tự nghe và đo |
| 5 | Timeline | `vp-timeline` | `vp timeline build` (đuôi 1 giây mặc định) | — |
| 6 | Hoạt ảnh SVG | `vp-hoat-anh` | `vp animation init / sync / preview / lint` | — (tự xem tờ hình) |
| 7 | Trình chiếu | `vp-trinh-chieu` | `vp presentation build / check / preview / lint` | — (tự xem tờ khung, tự chấm độ khớp lời) |
| 8 | Render | `vp-render` | `vp render build / lint` | — (tự trích khung, đo) |
| 9 | Mix | `vp-mix` | `vp mix sfx / build / lint` | — (tự đo loudness, mức SFX) |
| 10 | QC tổng | `vp-qc-tong` | `vp final build / lint` | — (bảng điểm ≥ 85) |
| 11 | Đóng gói | `vp-dong-goi` | `vp package init` → viết chữ đăng → `vp package build / lint` | — |
| ✓ | Sản phẩm | — | `vp xuat projects/<slug>` | **ĐIỂM DỪNG 2:** gửi `san_pham/<slug>/<slug>_goi_dang.zip` + `script.md` + báo cáo |

(`vp …` là viết tắt của `python -m vp …`, chạy ở gốc repo.)

Mỗi công đoạn:
1. `vp gate <dự án> <công đoạn trước>` phải MỞ.
2. Làm theo skill của công đoạn.
3. `… lint` phải SẠCH.
4. **Tự xem hoặc nghe thật:** trích khung bằng ffmpeg, mở ảnh, đo.
5. Duyệt bằng `vp-kiem-duyet`.
6. Commit công đoạn kèm hai dòng attribution.

## 2. Vòng giọng đọc với máy chủ dự án
- VieNeu-TTS chạy trên Mac của chủ dự án, không chạy trong phiên.
- **Gửi đi:** `vp voice kit projects/<slug> --takes 3` → gửi `04_voice/bo_giong/<slug>_bo_giong.zip`, nhắc 3 bước trong `HUONG_DAN.md`:
  - giải nén vào `~/Documents/DEV_WORK_SUB/VieNeu-TTS/videoproduction/`;
  - chạy `tao_giong.py` trong môi trường VieNeu (`.venv` → `source .venv/bin/activate` rồi `python3 …`; `uv.lock` → `uv run python …`). macOS không có lệnh `python`;
  - gửi lại `<slug>_giong.zip`.
- **Trong lúc chờ** làm được việc không cần giọng thật: vẽ hoạt ảnh (06) theo storyboard đã duyệt. Không khoá timeline trước khi có giọng.
- **Nhận về:** `vp voice nhap`. Thiếu câu hay kịch bản đã đổi thì gửi bộ mới. Đoạn nào lỗi thì gửi `tao_giong.py --only <mã>`.
- **Chỉ ghi vào máy chủ dự án** trong `~/Documents/DEV_WORK_SUB/VieNeu-TTS/`, và chỉ khi phiên có nối máy. Không nối máy thì trao đổi bằng file trong cuộc trò chuyện.

## 2b. Luật mở bằng vấn đề (chủ dự án duyệt 28/12/2026, ưu tiên hơn các bài học cũ bên dưới)
Số liệu 4 video (ảnh đêm, Wi-Fi, khỉ, bạc hà) chỉ 34–42% ở lại xem: cả 4 lộ đáp án ở câu thứ hai, và giây 0–2 là poster đứng yên. Tập sầu riêng (88 s) giữ 57,9% vì giữ kín đáp án. **Không rút ngắn video để làm đẹp chỉ số** — chất lượng nội dung là quan trọng nhất.
1. Câu đầu nêu một **vấn đề** (tưởng vô lý/không thể/có cái giá thật) dính tới người xem; đáp án và cơ chế không xuất hiện trong 3 câu đầu, trước khoảng giây 15 (SCR-Q02).
2. 10 giây đầu: thêm 1–2 điều lạ hoặc hậu quả, chốt bằng một câu hỏi. Bỏ câu 'Câu trả lời nằm ở…'.
3. Thân bài: mỗi 10–15 giây trả một phần rồi mở câu hỏi mới; một điều 'lạ hơn nữa'; câu cuối trả trọn vấn đề.
4. Khung 0 (vẫn `thumbnail: true`, phần tử có sẵn ở khung 0): cận cảnh vấn đề, vật chính ≥ 40% khung, **chuyển động lớn từ khung 0**; chữ móc 2–4 từ ≥ 96 px ở 1/3 trên vùng an toàn; nhãn loạt sau giây 5; khung đầu ngắn (≤ 2 s), đổi hình mỗi 2–3 giây trong 10 giây đầu, chưa dùng sơ đồ (DSN-C11).
5. Tên video và chữ bìa nêu vấn đề, không nêu đáp án (không 'nó lừa não bạn').

## 3. Bài học từ video đầu (áp dụng ngay, đừng đợi QC bắt)
- **Móc 2 giây (thay luật ảnh bìa cũ, 04/12/2026):** Shorts của kênh chỉ 40,5% người ở lại xem (28 ngày) — chỉ số này đo vài giây đầu. **Không mở bằng ảnh bìa tĩnh im lặng.** Lời vào từ 0 s; câu đầu ≤ 12 âm tiết và chính là điều bất ngờ (vd. "Gương mặt bạn thấy mỗi ngày, người khác chưa từng thấy."); câu hai trả lời/hứa trước giây 5. Khung 0 là cảnh nhận ra ngay, đang chuyển động, chữ móc ≥ 80 px và Khỉ hiện sẵn (không enter) — khung này kiêm ảnh đại diện (`thumb: true`). Có thay đổi hình lớn trong 3 giây đầu. Kiểm bằng `run_check("script_hook", …)` (vp/checks/script.py) cho tới khi chủ dự án duyệt đưa vào checklist.
- **Chọn chủ đề và tiêu đề theo số liệu kênh** (`channels/khi-kham-pha/analytics.yaml`, cập nhật mỗi khi chủ dự án gửi số mới): tiêu đề **khẳng định** (sự thật lạ về "bạn", hoặc con số lớn + nghịch lý) giữ 46,7% người xem, tiêu đề "Vì sao …?" chỉ 34,5%; câu hỏi sách giáo khoa quen thuộc (trời xanh 24,9%, biển mặn 32,8%) thấp nhất. Luật: tiêu đề = chữ móc khung 0 = câu đầu (cùng một điều bất ngờ); không mở đầu tiêu đề bằng "Vì sao"; không đặt yêu cầu làm theo vào tiêu đề ("Nhìn 20 giây…", "Đạp xe 20 phút…": 37,4% so với 46,0% của tiêu đề khẳng định) — thử thách để ở câu 2; chủ đề quen thì đổi góc thành điều người xem chưa biết ("Bầu trời lẽ ra phải màu tím"). Câu đầu nên là một hình ảnh cụ thể hoặc một con số.
- **Độ dài** (xem luật 35–45 s bên dưới), một mạch ý; lời kêu gọi gộp một câu. Độ dài không quyết định tỉ lệ ở lại xem (video 55 s vẫn thấp nhất) nhưng giúp xem hết và xem lại.
- **10 giây đầu quyết định nửa số người xem** (đường giữ chân video đạp xe: 102% ở 4 s → 66% ở 6 s → 50% ở 9 s). Luật:
  1. **Câu 2 phải leo thang**: một sự thật lạ thứ hai hoặc một câu hỏi cụ thể ("…một trái tim ngừng đập mỗi khi nó bơi"), không bao giờ là câu bảo đảm ("các nhà khoa học đã đo được", "đây không phải tin đồn") — câu đó làm rơi 36 điểm trong 2 giây.
  2. **10 giây đầu ở lại trong cảnh có nhân vật/vật thật**; sơ đồ đầu tiên đặt chồng lên cảnh (lớp phủ), chưa chuyển sang nền xanh đậm kiểu bài giảng.
  3. **Đổi hình ≤ 2 giây một lần trong 10 giây đầu** (tách khung, zoom, lớp mới bật ra); sau đó 2–4 giây.
  4. **Chủ đề**: ưu tiên sự thật lạ về cơ thể, vật thể, động vật hơn lời khuyên ("làm X giúp Y").
- **Độ dài mục tiêu 35–45 s** (thay 45–60 s): phần trăm xem trung bình video 57 s chỉ 30,2%; bớt một ý phụ thay vì nói nhanh. Câu kết nối về câu mở để người xem xem lại.
- **Chữ là phần tử chữ thật ≥ 48 px** trên tấm nền. Không vẽ chữ nhỏ trong hình SVG: nó không qua được luật cỡ chữ và đọc không ra trên điện thoại.
- **Khung dọc 1080×1920**, vùng an toàn chung của Shorts/TikTok/Reels: x 6,1–83,9%, y 11,5–75,9%.
- **Màn kết:** logo + "Cảm ơn bạn đã xem!" + nút ĐĂNG KÝ; lời kêu gọi của kênh. **Không gắn nhãn AI** (chủ dự án bỏ từ 08/12/2026, cả màn kết, mô tả và khai báo khi tải lên); storyboard không còn dòng "Giọng đọc tạo bằng AI".
- **Timeline** tự chừa đuôi 1 giây sau lời cuối. Phụ đề tự ngắt theo hơi đọc thật: ưu tiên sau dấu câu, không cắt giữa cụm.
- **SFX** tự tổng hợp, mức giọng − 8 LU. Nếu chủ dự án thấy nhỏ trên loa điện thoại thì nâng `gain_db` trong `channels/khi-kham-pha/sfx.yaml`. Không nhạc nền trừ khi chủ dự án muốn.
- **Cảnh thật** (`kind: scene`, màu tự nhiên) luôn là lớp dưới cùng. Khỉ phản ứng 2–3 lần ở điểm nhấn. Văn phong nghiêm túc vừa phải, thân thiện.
- **Hình ánh sáng nhiều màu** (lăng kính, sóng, tia màu): đánh dấu `spectrum: true` trong storyboard → được dùng 7 màu quang phổ ở cả DSN-A06 và ANI-A03 (chủ dự án duyệt 29/11/2026).
- **Vòng `flow` của storyboard trôi cả hình xuống**: sai với sóng ngang. Dùng chuyển động lớp `along` (chấm chạy dọc đường `data-flow`). Cảnh có `shimmer` phải khai motion theo lớp (mây bob, vệt nắng twinkle).
- **Ghép thử bằng hình thật trước khi duyệt 06** (ảnh SVG đặt theo box storyboard, chụp bằng Chrome): bắt được hình bị viewBox cắt cạnh thẳng, dải màu bị dồn góc, chấm chìm trên nền tối.
- **Sơ đồ nhiều tia** (tia trưa/chiều kết thúc ở một người quan sát): tính toạ độ điểm chung theo % khung rồi quy đổi vào từng ô để các hình khớp nhau.
- **Không dùng dấu `~` trước số trên màn hình** (nhỏ, trên điện thoại đọc thành dấu trừ): viết "gần 300 km/h". Nhãn bật bằng `pop` nảy to ~10%: chừa lề với cạnh vùng an toàn.
- **Khung chỉ có hình tĩnh ≥ 4 s** (vd. mặt cắt cánh trước khi dòng khí vào) bị RND-A04 chặn: cho một lớp chuyển động nhẹ (gió bob ngang) ngay từ 06.
- **`voice calibrate --apply` ghi lại channel.yaml và làm mất chú thích** (ghi chú duyệt): sau khi chạy, khôi phục các dòng `#` bằng `git diff`.
- **Kiểm giọng khi không nghe được**: đếm đỉnh âm tiết từng câu × 3 lượt so với số âm tiết kịch bản (0,86–1,07 là bình thường) + mép đầu/cuối ≥ 30 dB dưới mức đoạn; ghi rõ cách kiểm, chủ dự án nghe lại ở bản cuối.
- **Làm lại theo video mẫu** (máy bay 400 tấn): mở bằng so sánh quy mô đời thường (400 tấn = 300 ô tô), mỗi ý một ví dụ cầm nắm được (tay ngoài cửa xe, mái chèo), có một phép tính khép lại bài toán đã mở, và gỡ một hiểu lầm phổ biến có nguồn. Không nêu tên hãng dù video mẫu có.
- **Tốc độ đọc thật nhanh hơn ước tính** thì khung ngắn lại: chạy `script estimate` sau `voice calibrate` rồi `design lint` ngay, DSN-A07 hay trượt ở nhãn dài.
- **Khung chỉ có nét đứt mảnh trôi** vẫn bị QC đo là tĩnh (4,4 s ở khung hiểu lầm): chuyển động mang nghĩa phải đủ lớn — chấm chạy dọc đường, vật đổi chỗ.
- **Lưới vật nhỏ trên cảnh** (khối 300 ô tô): đặt tấm nền dưới lưới, kẻo mây/cảnh lộ qua khe trông như lỗi.
- **Chủ đề không có trong bảng màu kênh** (Black Friday cần đen và đỏ mực): thêm màu vào `brand.colors` của riêng brief, ghi giả định nêu rõ chỉ dùng cho vật nào; không sửa checklist.
- **Chuyển động lớp `bob`:** `amp` là biên độ dọc, `ax` là biên độ NGANG bằng số px — không phải tên trục (`"ax": "x"` làm player ra `translate(NaN …)`).
- **Khung giữ hình lâu (ngày tháng đọc dài, biểu đồ sau khi sụp):** cờ bay nhỏ hay đường mảnh không qua RND-A04/QC; dùng camera tiến chậm ngay ở storyboard, hoặc một vật lớn chuyển động có nghĩa.
- **Mốc năm trên hình phải khớp nguồn đến từng năm** (1961 theo Snopes, không làm tròn thành 1960); hai dòng thời gian cùng nói về một tên gọi thì dùng cùng mốc.
- **Dòng thời gian nhiều mốc nhỏ** (SpaceX 80–88 s) bị QC đo là tĩnh 7,4 s dù mốc hiện lần lượt: chấm và nhãn nhỏ dưới ngưỡng. Cho mỗi mốc một chuyển động lớn (chấm chạy dọc trục, mốc phóng to) hoặc camera trượt theo trục.
- **Tin thời sự**: kể đúng khung pháp lý (giấy phép *có điều kiện*), nêu mốc hạn và bên phản đối; tên hãng chỉ là chủ thể tin, không logo. Xem lại phụ đề sau `timeline build`: cụm mới bị ngắt thì thêm vào `NO_BREAK` kèm test.
- **Chống tẻ nhạt** (chủ dự án chê bản 1 SpaceX "tẻ nhạt, chưa chi tiết, không gây tò mò"): mở bằng nghịch lý, rồi tin thật, rồi **một bí mật để dành** ("Khỉ để dành đến cuối nhé") và trả đúng chỗ; mỗi con số đổi ra thứ người Việt cầm nắm được (điện cả Việt Nam theo EVN, số hộ gia đình, cái phích); thêm một chi tiết lạ có thật; kết bằng câu hỏi chọn phe để mời bình luận. Nêu đúng tên cơ quan (không chỉ "nước Mỹ").
- **Tên nước ngoài khó đọc** (SpaceX): hỏi chủ dự án cách đọc khi họ đã chê, và khai `meta.pronunciation_probes: {từ: [cách 1, cách 2, cách 3]}` — bộ giọng tự đọc thêm câu thử vào `ket_qua/thu/`, `voice nhap` chép về `04_voice/thu_phat_am/`. Tránh thanh huyền nặng ("sờ") ở âm đầu cụm phụ âm; dùng "xơ".
- **Viết lại kịch bản sau khi đã có giọng**: xoá `03_animatic/scratch_voice/` cũ trước khi dựng animatic theo ước tính, kẻo animatic lấy lời cũ ("nguồn lời: mixed"). Bộ giọng chỉ cần cổng `script`, nên gửi ngay rồi vẽ hình trong lúc chờ.
- **Người trong cảnh phải dễ thương** (chủ dự án chê 'quá xấu' 1/12/2026): mắt to có đốm sáng trắng, lông mày, má hồng (cam 35%), tai, tóc có kiểu, vai–tay–chân–giày rõ; tay áo có viền mờ để tách khỏi thân; **viền da mảnh** để da không chìm vào tường màu cát (đổi tường nếu trùng). Dùng chung `figure()`/`baby_lying()` trong `canh.py` của dự án vi-sao-khong-nho-luc-be. Ghép thử với Khỉ: đừng để Khỉ che mặt đồ vật. Hình người phải đúng nghiên cứu (bé trong máy chụp đang thức thì mở mắt).
- **Không khẳng định tuyệt đối khi không cần** (chủ dự án 1/12/2026: bỏ 'nhanh nhất vũ trụ'): thay bằng phép so sánh đo được có nguồn ('đủ chạy quanh Trái Đất bảy vòng rưỡi', NASA).
- **Chữ hai dòng luôn đặt `\n` cố định**: để trình duyệt tự ngắt thì hay rơi một chữ xuống dòng ('tốc độ ánh / sáng'). Sau `voice calibrate`, kiểm lại thời gian đọc chữ theo **độ dài thật của từng câu giọng** (0,3 s/từ + 1 s), không chỉ theo ước tính.
- **Video nhiều câu (≥ 28 đoạn)**: `timeline build --breath 0.45 --breath-scene 0.8` cho nhịp Shorts gọn (mặc định 0,6/0,9 chèn gần 20 s lặng). Đọc lại toàn bộ phụ đề sau timeline: cụm hai âm tiết bị ngắt thì thêm NO_BREAK có test.
- **Sơ đồ chỉ có chấm nhỏ chạy** vẫn bị RND-A04 coi là đứng hình: thêm một lớp dập dềnh lớn mang nghĩa (Mặt Trời nhìn thấy nhấp nhô ở sơ đồ khúc xạ).
- **Đo hoạt động hình trước khi chấm QC** (video bắn trúng Sao Hỏa 1/12/2026): đoạn 4–5,3 s ít chuyển động (sơ đồ có chấm nhỏ, thanh tốc độ, ăng ten) nên sửa ngay — thêm nhấp nháy cho dấu nhấn, chấm to hơn, vật nhích mạnh hơn — rồi render lại; cả video không còn đoạn ≥ 4 s.
- **Sơ đồ quỹ đạo dùng một hệ toạ độ chung** (Mặt Trời, bán kính quỹ đạo, hàm `pol()`/`elip_pt()` trong `canh.py`) cho cảnh nền và mọi lớp phủ cùng cỡ 540×960: lớp phủ khớp tuyệt đối, đổi một số là cả bộ đổi theo. Hành tinh quay thật bằng `rotate` quanh tâm Mặt Trời (chu kỳ âm = ngược chiều kim đồng hồ). Trôi ngang lặp dùng `rise` với `dy: 0.01` (dy = 0 bị thay bằng mặc định).
- **Chữ đăng không nêu điều video không nói** (vd. 'của NASA' khi lời đọc không nhắc NASA).
- **Gợn sóng `along` + `shape: ripple`**: đường ẩn phải ghi `data-flow=""` (rỗng) thì cỡ lấy từ `size` của motion; ghi `data-flow="1"` là gợn rộng 1 px (vô hình) → khung tưởng có chuyển động nhưng QC đo là tĩnh. Cỡ hợp lý: 20–26 px, cách nhau 50–65 px.
- **Đo hoạt động hình trước khi render cả bài**: chép `vp/js/render.mjs` sang /tmp, cho vòng lặp bắt đầu ở `spec.start`, render riêng đoạn nghi ngờ rồi chạy `final_tools.activity()` — mỗi lần render cả bài mất ~6 phút. Nét cam mảnh trên nền xanh đậm thường chỉ ~0,001: cần nét dày, vòng rung, nhấp nháy về 0.
- **Video có phép thử người xem tự làm** (điểm mù, ảo giác): đặt vật thử trong vùng an toàn, tính khoảng cách nhìn từ bề ngang màn hình (≈ 7 cm), chừa 3 s lặng không SFX; vật thử phải đứng yên nên lấy chuyển động từ chỗ khác (gợi ý cách làm trượt qua lại) — vòng nhỏ quay quanh điểm nhìn không đủ ngưỡng QC.
- **Ảnh bìa vẽ chữ trong SVG**: dải chữ phải nằm trong vùng an toàn chia 2 (x 33–453 trên 540) — thu về 108×192 để soát trước khi render.
- **Không dùng bộ lọc nhoè SVG (`feGaussianBlur`) cỡ lớn**: Chrome vẽ bộ lọc theo từng ô, lộ ô vuông sắc cạnh ở tờ ghép và có thể cả ở bản render. Hình cần nhoè (phép thử thị giác, nền mờ) dựng bằng dải chuyển màu (`linearGradient`/`radialGradient` mờ dần về trong suốt).
- **Phép thử cần hình đứng yên** (hiệu ứng Troxler): RND-A04 đo bằng `freezedetect −60 dB` trên cả khung, nên chuyển động nhỏ hay màu nhạt trên nền nhạt (kim trắng trên nền kem) vẫn bị coi là đứng hình. Cho một vật quay đủ lớn và tương phản mạnh (kim trắng viền xanh đậm bán kính ≥ 90/540, quạt mờ kéo theo), rồi render thử riêng đoạn đó: đo ở −60 dB và nới gấp đôi (−54 dB) vẫn không có đoạn tĩnh ≥ 1 s.
- **Lời đếm giờ** ("còn mười lăm giây"): sau khi có giọng thật và dựng timeline, đo mốc từng lời đếm rồi chỉnh độ dài các đoạn `silent` cho lời khớp đúng đồng hồ. Lời đếm ngắn hơn 1 giây được bộ dựng timeline kéo phụ đề vào khoảng lặng ngay sau (TML-A03).
- **Bộ phận cơ thể vẽ cận cảnh** (cánh tay, bàn tay, mắt): phải đúng giải phẫu dù vẽ phẳng — cẳng tay thon dần về cổ tay, mu bàn tay, ngón cái tách riêng, bốn ngón dài ngắn khác nhau; vẽ viền một lượt rồi tô một lượt cho liền khối. Chủ dự án bắt lỗi cánh tay thẳng đều + bàn tay tròn 4 ngón bằng nhau (3/12/2026). Xem từng cảnh ở cỡ lớn (`rsvg-convert`) trước khi duyệt, không chỉ ở tờ ghép nhỏ.
- **Giữ chân người xem** (chủ dự án yêu cầu 3/12/2026 cho video mũi): câu móc là bí ẩn chưa gọi tên + lời hứa trả ở cuối ("đến cuối video bạn sẽ khó quên được nó"); nhiều phép thử người xem tự làm (mỗi phép thử chừa 1,5 s lặng); hứa trước số lý do và nói "cái cuối lạ nhất"; mỗi lý do kết bằng một câu mở sang lý do sau; dành một chi tiết bất ngờ có nguồn cho gần cuối; câu kết trả đúng lời hứa bằng chính trải nghiệm của người xem.
- **Số liệu 08/12/2026:** bạch tuộc 56,2% ở lại (câu móc khẳng định một điều kỳ lạ, vật lạ to ở khung 0) — ngón tay nhăn 34,3% (câu móc phủ định "không phải vì…", chữ khung 0 dài 58 px, vật chính nhỏ). Luật: câu móc **khẳng định điều lạ**, không mở bằng phủ định; chữ khung 0 ≤ 5 từ, ≥ 72 px, 2 dòng; **vật gây tò mò chiếm ≥ 40% khung 0** (cận cảnh), không phải cảnh rộng chung chung.
- **Móc giữa bài (đường cong đạp xe 08/12):** sau 15 s người xem trượt đều. Ở khoảng 12–18 s đặt một câu hỏi mở hoặc lời hứa ("Lạ hơn nữa…", "Nhưng điều bất ngờ nhất là…") và chỉ trả lời ở 25–30 s; giữ video ≤ 42 s.
- **Thời lượng Short 90–120 giây (chủ dự án chọn 10/12/2026 10:19, thay mức 35–42 s cũ):** kịch bản khoảng 420–520 âm tiết, 3 ý chính, mỗi ý có ví dụ cầm nắm được và một bất ngờ; móc mở đầu như cũ; cứ khoảng 25–30 giây có một câu hỏi móc mới và câu trả lời trong vòng 10 giây; không quá 2 sơ đồ liền nhau; đổi hình 2–4 giây.
- **Số liệu 10/12/2026 (sáng cao hơn: xem TB 18 s / 42,5 s, nền tảng ngừng đẩy sau 6 giờ) — chủ dự án chỉ đạo 10/12: KHÔNG rút ngắn thời lượng, tập trung vào chất lượng nội dung và chủ đề:** ưu tiên động vật kỳ lạ, quy mô khổng lồ; tạm dừng chủ đề cơ thể người; mỗi câu phải có một điều mới hoặc bất ngờ, không câu lấp chỗ; trả lời câu hỏi chính trước giây 25 rồi tiếp bằng một điều kinh ngạc thứ hai để giữ nửa sau.
- **Lời kêu gọi cuối gắn với tập sau** (chủ dự án duyệt 09/12/2026): "Theo dõi Khỉ Khám Phá để không lỡ tập sau nhé!" ngay sau câu giới thiệu tập sau; không dùng câu chung chung.
- **Ký hiệu trên hình phải được giải thích** (bình luận người xem video bạch tuộc 09/12/2026 hỏi chữ "Cu"): ký hiệu hoá học, viết tắt, thuật ngữ lạ phải có nhãn hoặc lời đọc nói rõ (vd. "Cu = đồng", "umami: vị ngọt thịt").
- **Timeline cộng thêm khoảng 3–4 giây** (nhịp thở + đuôi) so với giọng: viết kịch bản để giọng ước tính ≤ 37 giây. Giọng dài thì `voice synth --tempo 1.04` (giữ cao độ) và nhịp thở ngắn `--breath 0.15 --breath-scene 0.4 --question-extra 0`, ghi rõ vào báo cáo.
- **Kín khung, không mảng phẳng quanh nội dung** (22/12/2026, Facebook báo video bạch tuộc có "viền video" dù file đúng 1080×1920): khung sơ đồ trên nền một màu, màn kết nền trơn, dải dưới 24% để trống đều bị đọc như viền. Mọi khung là cảnh tràn bốn mép có chi tiết ở hai mép và dải dưới; sơ đồ đặt trên bảng đen hoặc trong phòng; màn kết có cảnh nền. Sau render chạy `python3 .claude/skills/vp-san-xuat/kiem_vien.py <video.mp4>`: tỉ lệ khung có hai cạnh đối diện phẳng nên dưới 20%.
- **Hai bản theo nền tảng (chủ dự án dặn 26/12/2026):** bản YouTube mang tên **Khỉ Hỏi Vì Sao** (dự án chính `projects/<slug>`), bản **Reels** mang tên **Khỉ Khám Phá** (dự án biến thể `projects/<slug>-reels`). Biến thể chỉ khác câu cuối và logo kết: chép cả dự án, đổi `slug` trong project.yaml, `brief.cta` + thêm biểu cảm `logo-kkp` vào `brand.mascot` của brief, lời đoạn CTA trong script, `A-KHI-LOGO.expression: logo-kkp`; giọng câu cuối lấy 4 lượt `S05-06_s1_t*.wav` của `projects/kem-danh-rang-nuoc-cam` (câu "Theo dõi Khỉ Khám Phá…"), thử riêng từng lượt rồi giữ lượt đủ âm tiết (t3 11/11); rồi duyệt lại lần lượt mọi cổng (cập nhật số khung, giây, số từ, LRA). Render biến thể chỉ dựng lại phần cuối (giữ khung cũ). Giao cả hai zip, ghi rõ zip nào cho nền tảng nào: **zip chính (Khỉ Hỏi Vì Sao) đăng YouTube Shorts và TikTok** (chủ dự án chốt 26/12/2026), zip `-reels` (Khỉ Khám Phá) chỉ đăng Reels.
- **Vẽ người và tay đúng tỉ lệ (chủ dự án chê 26/12/2026: bàn tay xấu, chim lìa cổ):** soi cỡ thật 1080 px mọi cảnh có người/vật sống trước khi duyệt 06. Tay cầm máy: lòng bàn tay nằm sau máy, ngón cái rộng ≈ 0,28 bề rộng máy, hai đốt có móng; các ngón sát nhau ôm mép. Đầu nhìn nghiêng cao ≈ rộng, cổ ngắn; người toàn thân đầu ≈ 1/7, đùi = cẳng chân, khớp gối/khuỷu đúng chỗ. Con vật: thân–cổ–đầu là một khối liền; chuyển động áp cho cả con, không tách đầu. **Lần ba (chủ dự án chê tiếp: 'rất gớm')**: không dựng tay bằng nét ống tròn hay chồng hình tròn — mỗi phần là một viền cong liền (hàm `_curve` trong `projects/luot-shorts/06_animation/_src/canh.py`, dùng lại `dien_thoai()` cho mọi video có cầm máy). Quy mọi số đo về cm theo máy rộng 7 cm: cổ tay 5,8 < bàn tay 8,4; gò ngón cái phủ góc dưới-trái máy và liền gót tay; ngón cái 3,0 + 2,5 cm, thuôn 2,2 → 1,8; bốn ngón sau máy chỉ lộ gờ ≤ 0,5 cm. Bộ phận gắn khớp (ngón cái, tay, cánh) dùng motion `swing` quanh khớp, không `bob` (bob làm gốc rời khỏi thân). Soi cả hai đầu cú lắc ở cỡ 1080 px.
- **Một video, một câu hỏi, một phép so sánh, một việc làm được** (chủ dự án chê 26/12/2026: video Lướt Shorts 'rất khó hiểu, không biết muốn truyền tải gì'). Bản cũ mở bằng ẩn dụ người xem chưa hiểu (máy đánh bạc) và nhồi 5 ý trong 60 s. Trước khi viết: (1) câu mở là trải nghiệm chung của người xem, không phải ẩn dụ; (2) câu hỏi nói thành lời ở ≤ 7 s; (3) MỘT phép so sánh xuyên suốt, đặt hai vế cạnh nhau (chim A / chim B) và dùng lại ở câu trả lời ('bạn = chim B'); (4) ý phụ ≤ 2, mỗi ý một câu; (5) một câu 'Tóm lại' trả lời thẳng câu hỏi; (6) kết bằng một việc người xem làm được, có nguồn. Thử: chỉ đọc các nhãn trên màn hình theo thứ tự mà vẫn hiểu được ý chính. Mẹo phải đúng nguồn (bài arXiv về ma sát không ủng hộ 'hẹn giờ', nên dùng 'lời nhắc mục tiêu' của Lyngs 2020).
- **Khung đầu phải có `thumbnail: true`** trong storyboard khi viết lại storyboard từ đầu, kẻo render không xuất ảnh bìa và gói đăng trượt PKG-A05.
- **Motion `rise`/`fall` chạy ngang phải có `dy` khác 0** (vd. 0.001): trình phát coi `dy: 0` là chưa khai và dùng mặc định −360, nên đoàn tàu tập AI trôi cả lên trời. Lớp chạy ngang qua một vật đứng yên (đầu máy) phải cắt bằng clipPath ở nhóm ngoài.
- **Cảnh tường trống + bàn trơn lộ mép phẳng** (tập AI: 60% khung có hai mép phẳng): mỗi cảnh phải có chi tiết ở mép trên (kệ sách sát trần, `vien_tren()`) và mép dưới (đồ vật trên bàn, `vien_duoi()` trong `projects/ai-doan-chu/06_animation/_src/canh.py`). Chạy `/tmp/vien.py` ngay sau render đầu.
- **Màn hình chỉ có con trỏ nhấp nháy vẫn bị đo là đứng hình**: cho chữ trôi lên liên tục (rise trong clip), không chỉ làm mờ một hai dòng.
- **Vẽ thú lớn (hươu cao cổ, chủ dự án chê 'quá xấu' rồi 'lỗi ở chân' 27/12/2026)**: không ghép thân hộp + cổ ống + chân cột. Dùng `projects/huou-cao-co-7-dot/06_animation/_src/huou.py` làm mẫu: (1) thân–cổ–đầu là MỘT đường viền cong liền (Catmull-Rom), dáng khác (cúi uống nước) thì viết đường viền riêng, đầu giữ nguyên hình và chỉ xoay/dời bằng phép đồng dạng, đừng uốn cổ quá 30°; (2) chân cắm sâu lên trong thân (thân vẽ sau che kín gốc), đùi/vai to thon dần xuống gối, cẳng mảnh, viền cong — không bao giờ để lộ mép cắt phẳng ở đầu chân; (3) bộ lông theo loài thật (hươu: lưới Voronoi mảng nâu ngăn bởi đường kem mảnh, chân mảng nhỏ dần, cẳng trơn); (4) đặt mốc theo số đo thật (cm) rồi quy đổi; soi ở 1080 px cả dáng đứng lẫn dáng phụ, kiểm đầu/đuôi không bị mép khung cắt.
- **Kiểm sự thật** bằng nguồn uy tín (USGS, NOAA, Britannica, cơ quan khoa học), ghi `sources`. Mô tả đăng phải khớp đúng các ý trong video.
- **`sources[].title` viết ngắn dạng "Tổ chức - Tên bài"**, tóm tắt để ở `note`: gói đăng TikTok/Reels lấy phần trước " - " làm tên nguồn. Sửa tiêu đề nguồn sau khi đã render thì cổng script → timeline và final hết hiệu lực (render, mix vẫn mở; dựng lại animatic/timeline ra cùng byte).
- **Hình sơ đồ tròn có tia mũi tên** (mặt cắt thân máy bay) dễ đọc thành mặt trời; thêm hai chấm thì thành mặt cười. Thêm chi tiết nhận ra được ngay (sàn, ghế) và xem lại ở cỡ lớn.
- **Mỗi sơ đồ phải tự có một lớp chuyển động lớn** (nhún 10–12 px cả khối hoặc từng phần), kể cả sơ đồ nền được phủ thêm lớp: chỉ nhấp nháy nét mảnh (thước đo, tia) vẫn bị freezedetect −60 dB coi là đứng hình (video gương: 4,23 s, phải render lại).
- **Sơ đồ so sánh hai thanh/hai cột cần chuyển động mang nghĩa** (thanh chạy đua, cột mọc lên), không chỉ chấm nhỏ: video đạp xe có nền vàng 4,7 s ở khung 'nhanh hơn 20%' dù lời vẫn chạy — QC trừ nhịp độ. Thêm 1–2 SFX nhẹ ở đoạn 5–30 s để giữ tai.
- **Cảnh có lớp trôi (`rise`)**: mặt đất, cát, nước để ở lớp nền đứng yên; chỉ vật rời (đá, rong, cây) trôi, đặt cách đều sao cho chu kỳ `dx` chia hết khoảng cách và cỡ/màu lặp theo thứ tự. Tờ ghép tĩnh không thấy chỗ nối: video bạch tuộc lộ cạnh vuông của mảng cát trôi, chỉ QC (mobile.png) mới bắt được.
- **Giữ người xem quay lại kênh** (28 ngày đến 08/12/2026: 99,4% người xem mới, 0 người xem thường xuyên): mỗi video thuộc một loạt trong `channels/khi-kham-pha/ke_hoach_noi_dung.yaml`. Chọn chủ đề tiếp theo từ kế hoạch (trừ khi chủ dự án đưa chủ đề). Khung 0 có nhãn loạt nhỏ ("Não bạn đang lừa bạn #3"); câu trước lời kêu gọi theo dõi hứa đúng tập sau trong kế hoạch; khi tập trước có bình luận, mở tập sau bằng kết quả bình luận. Viết bình luận ghim + tên danh sách phát vào báo cáo cuối (gói đăng chưa có ô riêng). Cập nhật `trang_thai` trong kế hoạch khi xuất.
- **Video tương tác bằng âm thanh** (ảo giác nghe): âm thử nghiệm là SFX `vocoded` tạo từ một đoạn giọng của chính video (`giọng nhiễu: <mã đoạn>`), đặt trong đoạn `silent` để không có phụ đề lộ đáp án; thẻ chữ dẫn dắt hiện trước tiếng (chữ cùng nội dung ở các khung liền nhau tính là một lần đọc). Mức +2 dB trong sfx.yaml (MIX-A08 chặn +4). Kiểm bằng số: ba lượt giống nhau từng mẫu, còn nhịp (tương quan đường bao ≥ 0,85), mất cao độ; nhờ chủ dự án nghe mức nhiễu trước khi đăng.
- **Phụ đề tiếng Anh** (chủ dự án yêu cầu 03/12/2026): viết `11_package/subtitles.en.srt` cho mỗi video trước `package build` (xem skill `vp-dong-goi`).
- **Nhân vật để minh hoạ lật trái phải**: vẽ một hàm nhân vật có chi tiết lệch rõ (ngôi tóc, kẹp tóc, nốt ruồi, lông mày, khoé miệng) và lật cả khối bằng `scale(-1 1)`; tính vòng khoanh từ cùng toạ độ gốc để khớp ở cả hai chiều.
- **Mặt cắt nhiều lớp mỏng** (ba lớp kính): một hình nền dùng chung viewBox + các lớp phủ (viền sáng, nứt, khe, dấu hỏi) để giữ vị trí qua nhiều khung; nhãn hai dòng ≥ 17 % bề rộng mới không tràn.

- **Lớp trôi lặp (rise/fall) có bản sao nằm ngoài viewBox**: SVG nhúng vào trang không tự cắt, dòng kiến/xe tràn khỏi ô. Bọc nội dung mỗi SVG trong clipPath đúng viewBox (id riêng từng hình) ngay ở script vẽ.
- **Lời hứa đếm số phải khớp**: "ba bí quyết, cái cuối khó tin" mà lời kể ba cái rồi thêm cái thứ tư → sửa trước khi gửi bộ giọng. Đọc lại cấu trúc móc–trả trước khi `voice kit`.
- **Nhịp thở timeline cộng thêm khoảng 10 % thời lượng** (0,6–0,9 s × số đoạn): ước tính 100 s thành 114 s. Muốn ≤ 100 s thì nhắm ước tính khoảng 88 s.
- **Kiểm chứng cả con số trong chủ đề chủ dự án đặt** (vd. "tàu 200.000 tấn bằng thép"): nói đúng vật mang sức nặng ("tàu thép chở đầy hàng, nặng hơn…" — phần lớn là hàng), và mọi phép so sánh quy mô phải có nguồn (máy bay 400 tấn = 747-400 cất cánh tối đa). Làm trước khi gửi bộ giọng, kẻo phải gửi lại.
- **"Chưa sâu, chưa thuyết phục"** (góp ý video tàu thép): giải thích tới tận cơ chế gốc bằng một con số cầm nắm được (áp suất theo độ sâu → 16 tấn mỗi m² đáy tàu), mỗi luật/quy định kèm chuyện thật sinh ra nó (tàu quan tài → vạch tải trọng; Titanic → công ước), và trả lời câu "vì sao thiết kế như vậy" (chia khoang = khay đá). Nối ý sâu với móc ngay từ đầu ("cũng chính nó quyết định số phận Titanic"). Bản làm sâu dài ~130 s: cân nhắc tách thành hai video.
- **Chủ đề cần người (em bé, mẹ, trẻ)**: chỉ asset `kind: scene` được dùng màu da/tóc tự nhiên, nên vẽ người trong cảnh (`sitter()/head()` ở `canh.py` của video ký ức em bé) và cho bộ phận chuyển động (chân đạp, tay vung) thành lớp riêng. Dẫn chứng khoa học: tên tạp chí + năm trên màn hình, lời đọc tránh tên tiếng Anh (không cần khai phát âm); kết quả trên chuột luôn nói "ở chuột".
- **Đối chiếu cue với giọng thật trước khi duyệt timeline**: chữ dài (≥ 6 từ) hay bị đặt sớm 1,5–2 s để đủ thời gian đọc — đổi chữ cho khớp vế câu đang đọc thay vì để chữ nói trước lời.
- **Khi bỏ giọng cũ để làm lại kịch bản**: `git rm` thư mục `03_animatic/scratch_voice` trước khi dựng animatic theo ước tính, kẻo animatic trộn giọng bản cũ ("nguồn lời: mixed").
- **Nhận file giọng sau một khoảng nghỉ**: xem `git log` trước khi `voice nhap` — phiên trước có thể đã xử lý chính file đó. Lỡ nhập lại thì `git checkout -- <dự án>/04_voice` và xoá `recordings_cu/`, không làm lại.
- **Chủ dự án gửi nhầm bộ giọng (`_bo_giong.zip`) thay vì kết quả (`_giong.zip`)**: so mã băm với bộ đã gửi, rồi nhắc đúng tên file kết quả và 3 bước chạy.
- **Làm sâu chủ đề**: giải thích cơ chế (vì sao, chứ không chỉ cái gì), thêm một ý bất ngờ ("không ai có lỗi"), nối với ứng dụng con người đã học (đèn điều tiết), kết bằng bài học khái quát; bỏ số liệu không công bố cách tính.

- **10/12/2026 20:09 — thử Short ngắn ~60 giây** (chủ dự án): số liệu YouTube cho thấy 65% người lướt qua ngay (video thìa) và người xem trung bình chỉ xem ~21 giây của video 100 giây. Ngắn nhưng không nông: chỉ đào sâu MỘT câu hỏi, mỗi ý có hình bằng chứng, nguồn gốc vẫn đầy đủ; bằng chứng hình ở giây 2; câu hỏi móc mỗi ~15 giây. Mục tiêu đo: ở lại xem ≥ 55%, xem trung bình ≥ 70% độ dài.

- **Khung 0 theo số liệu 28 ngày (15/12/2026):** (1) vật lạ to, màu tương phản mạnh (nâu/cam/vàng) trên nền tối hoặc đậm (rừng xanh đậm, xanh #0B3D91), chữ ≤ 5 từ cỡ 80 px; (2) câu móc được xưng "bạn" kèm sự thật con vật ("Phân của bạn hình gì? Con vật này…") — các video có "bạn" đứng đầu bảng ở lại xem; (3) không mở bằng yêu cầu người xem làm gì ("Nhìn…", "Thử…") — nhóm này thấp nhất.

## 3b. Cảm giác kênh: tò mò ngay → vỡ oà cuối (chủ dự án chốt 11/12/2026)
Số liệu "Buổi sáng bạn cao hơn" (43 s): ở lại xem 52,8%, giữ 100% tới giây 3 rồi rơi còn ~62% ở giây 8, sau đó giảm đều. **Không rút ngắn thời lượng** để chữa: giữ độ dài, sửa cách kể.
- **Giây 0–3:** câu móc lạ + bằng chứng hình (giữ luật cũ).
- **Giây 3–8 (vùng mất người nhiều nhất):** câu 2 làm bí ẩn *khó hơn*, không giải thích, không dẫn dắt. Có hình đổi mạnh ở giây 3–4.
- **Hứa hẹn rõ trước giây 10:** người xem biết cuối video sẽ có lời giải ("và câu trả lời nằm ở…").
- **Phần giữa là chuỗi manh mối, khoảng 8–10 s mở một câu hỏi nhỏ mới:** mỗi manh mối loại một giả thuyết sai hoặc thêm một mảnh ghép, chưa lộ đáp án.
- **Lời giải ở 1/3 cuối, kể chi tiết:** cơ chế từng bước, có hình mô phỏng, có con số. Mọi manh mối trước đó phải "khớp vào" lời giải: người xem tự nối được → cảm giác vỡ oà.
- **Câu chốt quay lại câu móc** với nghĩa mới, rồi mới tới giới thiệu tập sau và lời kêu gọi.
- Kiểm kịch bản bằng bảng: giây → điều người xem đang thắc mắc. Không ô nào được trống.
- **Số liệu 12/12 (3 video):** người xem bỏ đi đúng lúc video lộ thủ phạm. Sáng cao hơn: nói "đĩa đệm" ở giây 5,3 → rơi giây 3–8. Ngón tay nhăn: nói "dây thần kinh" ở giây 2 → rơi giây 3–7. Gương: 1 giây ảnh bìa im lặng + câu mở đời thường → rơi ngay từ giây 0,5; cấu trúc "ba lý do" khiến người xem biết còn dài. **Luật:** không nêu tên thủ phạm/cơ chế trước 50% thời lượng; không mở bằng ảnh bìa im lặng; không dùng cấu trúc liệt kê "có N lý do". (Luật "trả lời trước giây 25" ở mục 3 bỏ, thay bằng luật này.)
- **Số liệu 12/12 (cù lét, 40 s, ở lại 44,6%):** rơi từ giây 3 tới giây 13 (còn ~35%) — đúng đoạn nói "tiểu não đoán trước" (giây 6–10). Thêm hai luật: (1) không bảo người xem "thử ngay đi" ở đầu video — họ rời màn hình để thử; để lời mời thử ở cuối. (2) Chi tiết lạ nhất (thí nghiệm rô bốt trễ 1/5 giây) phải đưa lên giây 3–8 làm bí ẩn, không chôn ở giây 18–24. Câu móc không được là điều nhiều người đã biết; nếu đã quen, móc bằng nghịch lý mới.
- **Số liệu 12/12 (sứa bất tử, 1:45, ở lại 34,5%, xem TB 22 s):** câu 2 lộ luôn cơ chế ("quay ngược về thời bé"), rồi giây 6–25 là đoạn "lý lịch" (tên, cỡ 4,5 mm, màu, xúc tu, thức ăn) không phục vụ bí ẩn. **Luật:** cấm đoạn lý lịch con vật (nơi sống, kích thước, thức ăn) ở nửa đầu; mỗi chi tiết mô tả chỉ được xuất hiện khi nó là manh mối cho bí ẩn. Các tập gấu túi/ếch/hà mã có câu 3 kiểu "Đó là… sống ở…": theo dõi số liệu của chúng để xác nhận.

- **Số liệu 24 giờ đầu của 10 video (13/12):** tiêu đề/câu móc dạng **khẳng định lạ, cụ thể** ("Bạch tuộc có 3 trái tim, máu màu xanh" 74%, "đám mây nặng bằng 100 con voi" 50%, "thìa sắt và đũa gỗ lạnh như nhau" 50%, "bản đồ vị giác là sai" 47%) giữ người xem tốt hơn hẳn dạng **"Vì sao…?"** (nước biển 44%, máy bay 38%, giọng 35%, gương 26%, em bé 25%). Tin thời sự (SpaceX) không hợp kênh (7 lượt xem, 8%). **Luật:** câu móc là khẳng định lạ có con số/hình cụ thể, không mở bằng "Vì sao"; ưu tiên động vật kỳ lạ và so sánh quy mô; không làm tin thời sự. Shorts gần như không có lượt hiển thị ảnh bìa → bỏ qua CTR, đo bằng % đã xem và "ở lại xem".

- **Số liệu 13/12 (thìa 36,8% ở lại/46% xem; gấu nước 33,7%/52%):** cả 6 video cũ đều rơi đúng từ giây 3. Gấu nước: câu 2 'bé hơn hạt cát' đúng là điều lạ thứ hai nhưng giây 4,8–11 là lý lịch (1 mm, tám chân, rêu ẩm); thìa: lộ đáp án 'da chỉ biết mất nhiệt' ở giây ~8. **Hai thước đo, hai việc:** 'ở lại xem' (34–45%) do 1–2 giây đầu quyết định — khung 0 phải là hình lạ to + chữ ≤ 5 chữ + tiếng ngay; '% đã xem' do câu 2–3 và giữa video quyết định.
- **Số liệu 14/12 (gấu túi 1:41 — 45,3% ở lại/21% xem; ếch 1:47 — 45,9%/24%):** 'ở lại xem' tăng từ 34–37% lên 45–46% nhờ khung 0 mới (vật to, chữ ≤ 5 chữ, lời ngay). Nhưng đường giữ chân rơi từ giây 1–2 xuống ~30% ở giây 10–12: cả hai có 15 giây lý lịch (bạch đàn, thú có túi, hai ngón cái / ếch gỗ, Alaska, −45 °C) và **câu hỏi chính tới giây 20–22**. Luật: câu hỏi chính chậm nhất giây 8.
- **Giọng từ 15/12/2026 (chủ dự án: giọng phải lên xuống, nhấn nhá; đọc chậm 4,0–4,4 âm tiết/giây và 8–10% im lặng làm mất người xem):** `voice kit --takes 4`; `voice synth … --tempo 1.07 --pause-sentence 0.3 --pause-question 0.4 --lively 1.0` (chọn lượt lên xuống nhiều nhất); `timeline build --breath 0.25 --breath-scene 0.45`. Mức 1,15 / 0,15 s bị chủ dự án chê 'nhanh quá, dồn âm, nghe không kịp' (15/12) — ~4,7 âm tiết/giây là mức chốt. **Luôn có đoạn `kind: silent` 1,0 s ngay trước câu giới thiệu tập sau** (chủ dự án 15/12), khung hình giữ cảnh chốt không chữ. Giải thích bằng ví dụ đời thường người xem đã thấy (đá bào, bọt xà phòng…) trước khi nói thẳng cơ chế; không dùng thuật ngữ. Kịch bản viết kiểu nói: câu ≤ 15 âm tiết, nhiều '!' '?', tách từ khoá thành câu riêng ('Sai!', 'Cũng không.').

## 4. Khi cổng trượt hoặc phải sửa ngược
- Sửa ở **đúng công đoạn gây lỗi**, rồi dựng lại và **duyệt lại lần lượt mọi công đoạn sau nó**. Đổi một file làm cổng sau đóng (niêm phong bằng mã băm).
- **Duyệt lại sau khi sửa nhỏ:**
  - `vp review start`;
  - đọc lại sản phẩm;
  - chép phần chấm của lần ĐẠT trước, nhưng **cập nhật mọi con số và mốc đã đổi** (số khung, giây, PSNR, số cue…);
  - `vp review finalize`.
  Không ghi bằng chứng mình chưa kiểm.
- Chủ dự án yêu cầu thay đổi giữa chừng: hỏi một câu nếu có đánh đổi (nêu rõ đánh đổi), rồi làm và dựng lại từ công đoạn bị ảnh hưởng.

## 5. Kết thúc
1. `vp xuat projects/<slug>` → gửi file zip gói đăng cho chủ dự án và nhắc mở `UPLOAD.md`. Không tự tải lên nền tảng.
2. `python3 -m pytest -q` xanh → đẩy nhánh và mở PR: `gh api repos/Vinakiwata/videoProduction/pulls …`, cuối PR có dòng attribution.
3. **Báo ngắn:** tên video, thời lượng, điểm QC, 3 việc nên cải thiện cho video sau. Ghi bài học mới vào mục 3 của skill này nếu có.

## 6. Luật chiều sâu và mở đầu (chủ dự án duyệt 16/12/2026)
- **Thời lượng 75–90 giây**, ưu tiên chất lượng hơn độ ngắn.
- **Mở đầu 15 giây, 4 bước:**
  1. 0–3 s **đảo ngược**: trái điều người xem tưởng biết, không nhắc điều ai cũng biết;
  2. 3–8 s **bằng chứng lạ**: con số, loài có tên hoặc thí nghiệm cụ thể;
  3. 8–12 s **câu hỏi chính**: có mâu thuẫn bên trong, không đoán được, không lộ đáp án; tránh "từ đâu ra / là gì";
  4. 12–15 s **lời hứa**: xem hết được gì, chạm tới chính người xem.
- **Duyệt mở đầu trước:** gửi riêng 15 giây mở đầu kèm bảng tự chấm (Ơ lạ thế? / Thật không? / Vậy là sao?) để chủ dự án duyệt, rồi mới viết toàn bài.
- **Mở thêm câu hỏi giữa video:** khoảng 25–30 giây một lần, mở câu hỏi nhỏ trước khi trả lời câu cũ.
- **Ít tầng nhưng sâu.** Mỗi tầng gồm:
  - ví dụ đời thường;
  - cơ chế thật (một bước sâu hơn phép ví dụ);
  - chứng cứ: ai đo, đo thế nào;
  - hệ quả.
  Giữa các tầng có câu chuyển ý nối nhân quả.
- **Nhiều góc cạnh, có liên kết:** mỗi góc trả lời câu hỏi góc trước để lại; mỗi tập có ít nhất một góc chạm tới người xem (cơ thể, đời sống của họ). Không lặp cùng một khuôn giữa các tập trong loạt.
- **Không nhắc tên** giải thưởng hay nhà khoa học nếu không nói được họ tìm ra gì.
- **Mẹo nào cũng có một câu "vì sao".**
- **Giọng:**
  - bỏ `--lively` (không làm sinh động bằng độ to); độ to đều cả bài;
  - `--pause-sentence 0.45`; timeline `--breath-scene 1.1` khi chuyển vấn đề, kèm tiếng chuyển nhẹ và đổi hình;
  - câu 10–20 âm tiết, không cắt vụn câu chỉ để tạo nhịp.

## 7. Bài học từ số liệu giữ chân TikTok (16/12/2026)
Cá mập Greenland: 45,9% ở lại, xem trung bình 22 s/79 s, còn 25% ở giây 30. Chim choắt: 48% ở lại, 28 s/74 s, còn 34% ở giây 30. Ai qua được giây 30 thì xem gần hết, nên lỗi nằm ở 0–30 s.
- **Khung 0 phải đang chuyển động** (hành động, vật đang bay/ăn/rơi). Không mở bằng ảnh bìa đứng yên; ảnh bìa xuất riêng ở công đoạn đóng gói.
- **Không trả lời câu móc trong mở đầu.** Cá mập lộ "150 tuổi mới trưởng thành" ở giây 3, sau đó đổi sang câu hỏi khác là "làm sao biết tuổi", nên người xem đã được trả công và rời đi. Giữ một ẩn số tới sau giây 15, và không đổi câu hỏi giữa chừng.
- **Không rào đón ở câu đầu** ("có thể", "có lẽ"). Nói điều chắc chắn có nguồn.
- **Con số lớn phải quy đổi** ra thứ người xem cảm được: đời người, quãng đường quen thuộc, vật trong nhà. Không bắt người xem tự tính nhẩm.
- **Đoạn "các cách không dùng được" hoặc "đoán sai" tối đa 1 câu (khoảng 4 s).** Câu trả lời đầu tiên có trước giây 20 (cá mập 31,5 s, chim 32 s là quá muộn).
- **Lời hứa phải có yếu tố bất ngờ**, ví dụ: "câu trả lời nằm trong con mắt nó, và liên quan tới bom hạt nhân".
- **Chỉ số mục tiêu:** ở lại ≥ 60%; còn ≥ 45% ở giây 30. Sau mỗi tập, chủ dự án gửi ảnh biểu đồ để đối chiếu.

## 8. Bài học từ tập dứa bị chê và làm lại (16/12/2026)
- **Một video chỉ một cơ chế**, kể được trong 3 câu nhân quả; ý nào không nằm trong chuỗi đó thì bỏ dù hay. Gửi chủ dự án **câu chuyện 3 câu và khung chính vẽ thật trước khi thu giọng**.
- **Ví dụ và bằng chứng phải quen với người Việt** (ướp thịt bò với dứa), không lấy thí nghiệm của bếp phương Tây (thạch).
- **Hình đi một mạch trên vật thật:** cơ chế đặt trong kính lúp ngay trên vật (lưỡi, thịt), máy quay zoom_through vào; không nhảy sang sơ đồ trừu tượng nền xanh.
- **Hình có khối:** gradient giữa các màu đã duyệt và đổ sáng (ANI-A03 chấp nhận vì chỉ đếm mã màu); id gradient phải có tiền tố riêng mỗi asset. Render chậm gấp đôi (~11 phút): chạy nền, không dùng timeout 590.
- **ve_hinh.py giữ hàm svg(vb, …) riêng**; dùng svg của canh.py (viewBox cố định 540×960) làm bẹp nút THEO DÕI.
- **QC chấm theo người xem**: nghe một lần có hiểu không, nhìn có biết là gì không, các phần có nối nhau không.

## 9. Bài học 17/12/2026 (bọ Namib, bạch tuộc, sầu riêng, số liệu Facebook)
- **Chủ đề phải lật ngược điều người xem tưởng đã biết.** Nghe tựa đoán được kết ("chuối làm trái cây chín") là bỏ. Câu móc khung 0 là một sự thật ngược đời ("Mùi sầu riêng không dành cho bạn").
- **Khung 0 đọc được khi tắt tiếng:** Facebook gấu Bắc Cực 62,6% bỏ qua, rơi mạnh 3–12 s. Chữ khung 0 phải là nguyên ý câu móc (≤ 2 dòng 80 px), không chỉ một từ khoá.
- **Một chi tiết đáng chia sẻ** mỗi tập (mẹo dùng được ngay hoặc đối chứng bất ngờ). Meta dùng dự đoán chia sẻ để xếp Reels.
- **Chống khuôn mẫu** (YouTube "nội dung không xác thực" xét cả kênh): đổi kiểu mở đầu, bố cục, vật dẫn chuyện giữa các tập; không lặp y một khung cảnh.
- **Chữ trong kịch bản viết đúng chính tả, cách đọc để ở `meta.pronunciation`** (Namib, Malaysia). Viết "Na míp" vào lời là phụ đề sai.
- **Không tin lượt máy tự chọn:** đoạn có tỉ lệ âm tiết < 0,8 thì đếm cả 4 lượt thô, chọn lượt đủ chữ (dời tạm lượt khác ra, `voice synth --only`), rồi trả file về.
- **Bù độ to câu ngắn** đã nằm trong `vp/voice.py`: độ lệch LUFS giữa các đoạn phải ≤ 0,3 LU.
- **Sau `final build` đọc `activity.json` dead_segments**: đoạn ≥ 4 s là sửa motion của cảnh đó (biên độ ≥ 40 px hoặc vật chính lắc), không để vàng.
- **Giải phẫu đúng:** con vật nhìn chính diện phải đủ hai mắt; vật bơi phản lực thì tia nước ở phía sau. Soát giải phẫu trước khi gửi khung.
- **Đoạn tài liệu số liệu thật của kênh:** `claude/thuat-toan-youtube-facebook.md` trong Project.
- **Công thức `bob` trong `vp/web/player.js`: `amp` = biên độ DỌC (px), `ax` = biên độ NGANG (px), KHÔNG phải góc.** `ax: 90` làm hình lắc ngang 90 px (lỗi trứng trôi ở cá ngựa, két lệch ở sắn). Khí, hơi bay lên: `amp` 30–50, `ax` 0. Lắc ngang nhẹ: `ax` ≤ 12. Sau khi render, trích khung giữa mỗi khung hình để soát vật bị trôi lệch.
