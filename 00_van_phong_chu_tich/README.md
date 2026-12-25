# Văn Phòng Chủ Tịch & Ban Điều Hành

Kênh giao tiếp 2 chiều qua Thư ký riêng Babi, điều phối CEO Minh Anh và bộ nhớ bài học toàn công ty.

## Danh sách nhân sự

| Cấp | ID | Họ tên | Vai trò | Model AI | Kỹ năng | Ghi chú |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **OWNER** | `owner` | Nam | Chủ tịch | `human` (`none`) | — | Chủ tịch / Founder. Giao việc và nhận báo cáo duy nhất qua Thư ký riêng Babi. |
| **L5** | `babi` | Babi | Thư Ký Riêng | `gemini-4-neon` (`high`) | Excel (KPI Dashboard), Word (Báo cáo điều hành), PPT (Slide trình Chủ tịch), superpowers (brainstorming, planning), addyosmani/agent-skills (quality gates), ponytail (tối giản) | Cầu nối 2 chiều duy nhất: nhận chỉ đạo từ Nam → truyền đạt xuống CEO Minh Anh; nhận báo cáo từ CEO → tổng hợp ngắn gọn báo cáo lại cho Nam. |
| **L5** | `ceo` | Minh Anh | CEO | `gemini-4-carbon` (`high`) | PPT (Pitch Deck & Chiến lược), Excel (Mô hình tài chính), Word (Kế hoạch kinh doanh), superpowers (writing-plans, review), addyosmani/agent-skills (SDLC), ponytail (YAGNI) | Điều hành toàn bộ 4 khối chuyên môn theo chỉ đạo Babi truyền đạt và báo cáo lại cho Babi. |

## Đầu ra riêng của phòng

Lưu toàn bộ file làm việc, báo cáo và sản phẩm của phòng này tại `00_van_phong_chu_tich/output/` (tách biệt hoàn toàn khỏi các phòng khác).
