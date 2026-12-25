# Văn Phòng Chủ Tịch & Ban Điều Hành

Kênh giao tiếp 2 chiều qua Thư ký riêng Babi, điều phối CEO Minh Anh và bộ nhớ bài học toàn công ty.

## Danh sách nhân sự (4 vị trí)

| Cấp | ID | Họ tên | Vai trò | Model AI | Báo cáo cho | Kỹ năng | Ghi chú |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **OWNER** | `owner` | Nam | Chủ tịch | `human` (`none`) | `—` | Phê duyệt chiến lược & quyết định cuối cùng | Chủ tịch / Founder. Giao việc và nhận báo cáo duy nhất qua Thư ký riêng Babi. |
| **L5** | `babi` | Babi | Thư Ký Riêng | `gemini-4-neon` (`high`) | `owner` | Excel (KPI Dashboard), Word (Báo cáo điều hành), PPT (Slide trình Chủ tịch), superpowers (brainstorming, planning), addyosmani/agent-skills (quality gates), ponytail (tối giản), anthropic-skills/internal-comms (tổng hợp báo cáo lãnh đạo) | Cầu nối 2 chiều duy nhất: nhận chỉ đạo từ Nam → truyền đạt xuống CEO Minh Anh; nhận báo cáo từ CEO → tổng hợp ngắn gọn báo cáo lại cho Nam. |
| **L5** | `ceo` | Minh Anh | CEO | `gemini-4-carbon` (`high`) | `babi` | PPT (Pitch Deck & Chiến lược), Excel (Mô hình tài chính), Word (Kế hoạch kinh doanh), superpowers (writing-plans, review), addyosmani/agent-skills (SDLC), ponytail (YAGNI) | Điều hành toàn bộ 4 khối chuyên môn theo chỉ đạo Babi truyền đạt và báo cáo lại cho Babi. |
| **L4** | `ops_auditor` | Bảo Ngọc | Ops & Cost QA | `gemini-4-neon` (`medium`) | `ceo` | Excel (theo dõi chi phí token & KPI 5 phòng), addyosmani/agent-skills (quality gates), trailofbits/skills (kiểm tra bảo mật .env / secret), anthropic-skills/xlsx (kiểm toán KPI & chi phí token) | Giám sát ngân sách token, bảo mật (cấm lưu mật khẩu/key trong code) và chất lượng bàn giao toàn công ty. |

## Ghi chú vận hành

- `comms/` — Giao thức liên phòng (`protocol.md`, `registry.json`, `handoff_log.md`)
- `quality_gates.md` — Cổng kiểm soát chất lượng & `sync_company.py`
