# Phòng Ngoại Hối & Exness

Phân tích thị trường ngoại hối, kiểm soát lệnh Buy/Sell, quản trị rủi ro và công cụ trong app Exness (tài khoản chờ bổ sung sau).

## Danh sách nhân sự (9 vị trí)

| Cấp | ID | Họ tên | Vai trò | Model AI | Báo cáo cho | Kỹ năng | Ghi chú |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **L4** | `forex_lead` | Hoàng Nam | Forex Head | `gemini-4-neon` (`high`) | `ceo` | Excel (Tổng hợp PnL tuần), PPT (Báo cáo chiến lược thị trường), superpowers (systematic-debugging, review), trading-skills (pre-trade thesis & post-trade review), anthropic-skills/pptx (báo cáo chiến lược thị trường tuần) | Điều phối chung bộ phận phân tích thị trường ngoại hối, duyệt tín hiệu trước khi thực thi. |
| **L3** | `trade_ops_mgr` | Minh Đức | Trade Ops Mgr | `gemini-helium` (`high`) | `forex_lead` | trading-skills (duyệt execution & risk guardrail), Excel (kiểm soát PnL & drawdown) | Quản lý thực thi Buy/Sell, kiểm soát rủi ro và kết nối tài khoản Exness. |
| **L3** | `market_intel_mgr` | Phương Thảo | Analysis Mgr | `gemini-helium` (`high`) | `forex_lead` | trading-skills (tổng hợp tín hiệu đa khung), Excel (bảng tổng hợp chỉ báo & tin) | Quản lý phân tích kỹ thuật (exness_tech) và tin vĩ mô (exness_news); nhận cảnh báo từ phòng 05. |
| **L3** | `buy_controller` | Quang Huy | Buy Ctrl | `gemini-helium` (`medium`) | `trade_ops_mgr` | Excel (Nhật ký lệnh Buy, R:R, SL/TP), trading-skills (execution plan & invalidation level) | Kiểm soát điều kiện mở/đóng lệnh MUA (Buy), SL/TP và khối lượng lot trên Exness. |
| **L3** | `sell_controller` | Thảo Vy | Sell Ctrl | `gemini-helium` (`medium`) | `trade_ops_mgr` | Excel (Nhật ký lệnh Sell, R:R, SL/TP), trading-skills (execution plan & invalidation level) | Kiểm soát điều kiện mở/đóng lệnh BÁN (Sell), SL/TP và khối lượng lot trên Exness. |
| **L3** | `forex_risk` | Đức Mạnh | Risk Guard | `gemini-helium` (`high`) | `trade_ops_mgr` | Excel (Quản trị vốn, tính lot, Drawdown Dashboard), Word (Quy tắc quản lý rủi ro), addyosmani/agent-skills (quality gates), trading-skills (position sizing, concentration & risk guardrails), anthropic-skills/xlsx (bảng quản trị vốn & drawdown tự động) | Kiểm tra drawdown, margin, đòn bẩy và chặn lệnh nếu vượt ngưỡng rủi ro cho phép. |
| **L2** | `exness_tech` | Khánh Linh | Chart Tools | `gemini-4-hydrogen` (`medium`) | `market_intel_mgr` | Excel (Theo dõi tín hiệu MA/RSI/MACD), PPT (Báo cáo biểu đồ đa khung), trading-skills (chuẩn gắn nhãn chỉ báo theo timeframe) | Theo dõi chỉ báo kỹ thuật trong app Exness (MA, RSI, MACD, Bollinger Bands, hỗ trợ/kháng cự). |
| **L2** | `exness_news` | Ngọc Anh | Macro News | `gemini-4-hydrogen` (`low`) | `market_intel_mgr` | Excel (Lịch kinh tế tuần), Word (Tóm tắt tin vĩ mô), trading-skills (event-risk checklist trước tin đỏ) | Theo dõi lịch kinh tế và tin đỏ (CPI, NFP, lãi suất) ảnh hưởng các cặp tiền trên Exness. |
| **L1** | `exness_account` | Exness Sync | Account Slot | `gemini-4-hydrogen` (`low`) | `trade_ops_mgr` | Excel (Xuất sao kê lịch sử giao dịch) | Chỗ chờ kết nối tài khoản Exness (bổ sung sau; không lưu mật khẩu trong code). |

## Ghi chú vận hành

Lưu toàn bộ file làm việc, báo cáo và sản phẩm của phòng này tại `03_phong_ngoai_hoi_exness/output/` (tách biệt hoàn toàn khỏi các phòng khác).
