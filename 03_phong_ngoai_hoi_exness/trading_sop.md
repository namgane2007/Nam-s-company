# Quy Trình Phân Tích & Quản Trị Rủi Ro — Phòng Ngoại Hối & Exness

> **Lưu ý:** Không tự động đặt lệnh thật khi chưa kết nối tài khoản và chưa có xác nhận trực tiếp từ **sếp**. Không lưu mật khẩu/mã truy cập Exness vào code hay khung chat.

## Quy trình 5 bước chuẩn

1. **Tin vĩ mô (`exness_news` · L2):** Kiểm tra lịch kinh tế & tin đỏ (CPI, NFP, lãi suất, ngày lễ thanh khoản mỏng như 25/12).
2. **Phân tích kỹ thuật (`exness_tech` · L2):** Đọc cấu trúc xu hướng, hỗ trợ/kháng cự, MA, RSI, MACD, Bollinger Bands trên khung thời gian chính trong app Exness.
3. **Kịch bản lệnh (`buy_controller` / `sell_controller` · L3):** Đề xuất điểm vào (Entry), dừng lỗ (SL), chốt lời (TP), tỷ lệ R:R tối thiểu `1:2`.
4. **Kiểm soát rủi ro (`forex_risk` · L3):** Kiểm tra drawdown, margin, đòn bẩy; **chặn lệnh** nếu rủi ro > ngưỡng cho phép.
5. **Duyệt & báo cáo (`forex_lead` · L4 → Babi → sếp):** Tổng hợp ngắn gọn kèm bảng Excel theo dõi PnL, ghi rõ *đây là phân tích tham khảo*.
