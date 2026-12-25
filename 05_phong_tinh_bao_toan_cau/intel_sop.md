# Quy Trình Thu Thập & Kiểm Chứng Tin Tức Toàn Cầu (SOP)

## Thang chấm độ tin cậy bắt buộc (trước khi báo cáo sếp)

| Hạng | Ý nghĩa | Quy tắc xử lý |
| :---: | :--- | :--- |
| **A** | **Đã xác thực** | Có ≥ 2 nguồn uy tín độc lập hoặc thông cáo chính thức (chính phủ, Fed/ECB/SBV, Reuters, AP, Bloomberg). Được phép báo ngay. |
| **B** | **Đáng tin** | 1 nguồn uy tín lớn đưa tin, chưa có bên thứ hai xác nhận. Báo kèm nhãn *"Chờ xác nhận thêm"*. |
| **C** | **Chưa xác thực** | Chỉ mới xuất hiện trên mạng xã hội (X, Reddit, Telegram, YouTube). **Cấm coi là sự thật**; chuyển `fact_checker` kiểm tra chéo. |
| **F** | **Tin sai lệch / Giả mạo** | Bị nguồn gốc bác bỏ, ảnh/video cắt ghép, sai thời gian/địa điểm. **Loại bỏ ngay** và ghi cảnh báo vào sổ bằng chứng. |

## Quy trình 5 bước

1. **Thu thập (`social_osint` + `geo_analyst` + `macro_currency_scout`):** Quét mạng xã hội, báo quốc tế và lịch vĩ mô. Lưu URL gốc & thời gian (`archive-evidence`).
2. **Kiểm chứng (`fact_checker`):** So sánh claim-by-claim, kiểm tra ảnh/video (`verify-image`, `geolocate`, `chronolocate`), xét giả thuyết thay thế (`investigate-and-fact-check`), gắn hạng `A/B/C/F`.
3. **Đánh giá tác động (`geo_analyst` / `macro_currency_scout`):** Xếp mức `Thấp / Trung bình / Cao / Khẩn cấp`; nếu ảnh hưởng `XAU/USD`, `DXY`, `BTC`, dầu mỏ → gắn thẻ phối hợp phòng **`03_phong_ngoai_hoi_exness`**.
4. **Biên tập (`intel_briefing`):** Cô đọng 5 gạch đầu dòng (Chuyện gì xảy ra · Hạng tin · Tác động · Nguồn gốc · Hành động đề xuất).
5. **Duyệt & báo cáo (`intel_lead` → Babi → sếp):** Chỉ gửi tin hạng **A/B** (hoặc cảnh báo tin giả hạng **F** nếu đang lan truyền mạnh).
