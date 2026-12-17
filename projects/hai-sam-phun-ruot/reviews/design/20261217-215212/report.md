# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** hai-sam-phun-ruot
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-17T21:52:12+07:00 · **Chốt:** 2026-12-17T21:52:14+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:fb947a10cf72` |
| `01_script/script.yaml` | `849ecb717f01165f` |
| `00_brief/brief.yaml` | `c44ba5208c85b20d` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 25 đoạn kịch bản đều được phủ kín bởi 25 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 25 khung, 29 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 25 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 25 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 9 tiếng động, dày nhất 3 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 25 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Ghép thử 25 khung bằng SVG thật: mỗi khung một vật chính lớn trong vùng an toàn (hải sâm phun ruột trước cua ở khung 0, mặt cắt rỗng + dấu hỏi ở S01-03, lịch số 6 ở S01-04, kính lúp khe rách ở S02-05, hai càng cua tiền cảnh ở S03-01, cây hô hấp ở S05-02, ếch ở S05-07); chữ trên cùng không đè hình. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời: S01-01 ruột phun từ đuôi về cua; S02-02 mười thanh cứng dần khi cua chạm; S02-04 mũi tên ép thân; S02-05 sợi mô bung, khe rách; S02-06 ruột trượt ra lỗ sau; S03-02 sợi trắng dài về phía cua; S03-03 sợi quấn cua; S04-01 thằn lằn bỏ đuôi = hải sâm bỏ ruột; S04-02 ruột cam mọc từ dải màng; S05-02 chấm nước vào cây hô hấp; S05-04 cá ngọc trai chui vào lỗ sau. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | whoosh khung 0, khi ruột ra (S02-06) và sợi bắn (S03-02); pop ở 3 lần Khỉ và S04-03; bubble khi cá chui vào; click nút theo dõi. DSN-A09 đạt: ≤ 5 SFX mỗi 10 giây. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Phẳng có khối bằng gradient trong scene_palette, nét tròn, chữ thật trên tấm nền xanh đậm, nhãn loạt #19, Khỉ 3 lần (thắc mắc, ngạc nhiên, vui) + logo kết. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là từ khoá 1–4 từ (vd. 'không phải tự sát', 'dài gấp 20 lần', 'thở bằng hậu môn'), không chép câu; khung 0 'phun cả ruột ra ngoài' nói trọn ý khi tắt tiếng. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi cảnh là SVG sinh bằng canh.py, chuyển động bằng bob/twinkle/pulse_opacity theo lớp (ruột, cua, sợi, chấm nước, lịch); thân hải sâm bò bằng ax ≤ 24 px. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Hình tự vẽ; không nhân vật hay logo của người khác; Khỉ và logo là bộ nhận diện của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Mỗi đoạn là một khung mới (25 khung trong ~72 s), mỗi khung có lớp chuyển động; không khung tĩnh > 5 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Cùng hàm hs() vẽ hải sâm và cua() cho mọi khung, hải sâm luôn đầu trái đuôi phải, nằm trên cát cùng độ cao; mặt cắt dùng chính dáng hs() nên nhận ra cùng con vật. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-03-a:tham-hoi, S03-01-a:ngac-nhien, S05-01-a:vui-mung) và có mặt ở cảnh kết S05-08-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
