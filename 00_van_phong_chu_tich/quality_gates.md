# Quy Chuẩn Vận Hành & Cổng Kiểm Soát Chất Lượng (Quality Gates)

Khắc phục triệt để tình trạng làm đối phó, rườm rà, hoặc báo cáo khi chưa kiểm chứng.

## 1. Nguyên tắc vận hành tinh gọn (Fast-Track Execution)
- **Không tam sao thất bản:** Với việc thuộc 1 phòng ban, **Babi** định tuyến thẳng tới **Trưởng phòng + Chuyên viên thực thi**; chỉ đi qua đủ chuỗi liên phòng khi việc thật sự cần nhiều phòng phối hợp.
- **Tối ưu token:** Giữ nguyên phân tầng `Carbon` (CEO) → `Neon` (Babi, Trưởng phòng) → `Helium` (Manager, Senior) → `Hydrogen` (Ops). Không gọi model nặng cho việc lặp lại.
- **Làm thật, chạy thật:** Ưu tiên xuất ra sản phẩm chạy được (`.xlsx`, `.docx`, `.pptx`, `.mp4`, code đã chạy test) thay vì chỉ viết mô tả suông.

## 2. Cổng kiểm tra bắt buộc trước khi bàn giao (Pre-Ship Gates)

| Phòng ban | Tiêu chuẩn bắt buộc trước khi báo Babi → Sếp |
| :--- | :--- |
| **`00` Văn Phòng Chủ Tịch** | Kiểm tra `.gitignore` & không lộ mật khẩu/key (`ops_auditor`); mọi JSON & nhánh Git đồng bộ bằng `sync_company.py`. |
| **`01` SaaS & Kỹ Thuật** | Chạy test/script thực tế sau lần sửa cuối; không để file rác hay import hỏng (`qa_security` + `ponytail` + `superpowers`). |
| **`02` Nghiên Cứu Khoa Học** | 100% nguồn/DOI được xác minh thật (`citation_auditor`); bắt buộc rà giọng văn bằng `humanizer`; xuất `.docx`/`.pptx` chuẩn khi cần. |
| **`03` Ngoại Hối & Exness** | Không bịa số liệu giá; bắt buộc ghi SL/TP, R:R và cảnh báo thanh khoản/tin đỏ (`forex_risk` + `trading-skills`). |
| **`04` Văn Phòng Video AI** | **CẤM giao ảnh tĩnh zoom giả làm hoạt hình.** Phải kiểm tra **3 khung hình khác nhau** chứng minh tay/chân/miệng/mắt chuyển động thật, kiểm tra `ffprobe` âm thanh+hình ảnh, và **xóa frame tạm** sau khi render MP4 xong. |
| **`05` Tình Báo Toàn Cầu** | Đối chiếu ≥ 2 nguồn độc lập; gắn rõ hạng `A/B/C/F`; **cấm** chuyển tin chưa kiểm chứng (`C/F`) sang phòng Ngoại Hối hay Video. |
| **`06` Marketing** | Kiểm toán SEO (`seo-audit-skill`), tâm lý chuyển đổi (`marketing-psychology`), A/B test & tracking đo lường rõ ràng. |
