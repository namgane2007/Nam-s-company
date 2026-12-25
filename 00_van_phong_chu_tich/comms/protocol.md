# Giao Thức Giao Tiếp Liên Phòng Ban

Mọi phòng ban có **kênh giao tiếp chung** qua thư mục `00_van_phong_chu_tich/comms/` (có mặt trên **tất cả 6 nhánh Git**) và danh bạ hội thoại Antigravity trong `registry.json`.

## 1. Luồng phối hợp chuẩn giữa các phòng

- **Tình Báo Toàn Cầu (`05`) → Ngoại Hối & Exness (`03`):** Chuyển cảnh báo tin nóng **hạng A/B** ảnh hưởng `XAU/USD`, `DXY`, `BTC`, dầu mỏ, lãi suất.
- **Tình Báo Toàn Cầu (`05`) → Video AI (`04`):** Chuyển chủ đề nóng **đã kiểm chứng** để làm video YouTube/TikTok xu hướng.
- **Nghiên Cứu Khoa Học (`02`) → Video AI (`04`):** Chuyển kiến thức/nghiên cứu chuẩn học thuật thành kịch bản video giải thích (explainer).
- **SaaS & Kỹ Thuật (`01`) → Tất cả phòng (`02`–`06`):** Hỗ trợ tool, script Python, tự động hóa, kiểm tra bảo mật & giao diện.
- **Marketing (`06`) ↔ Video AI (`04`) & SaaS (`01`):** Phối hợp đóng gói sản phẩm, thông điệp bán hàng, SEO/AI-SEO, A/B testing và lịch đăng đa kênh.
- **Mọi phòng → Babi (`00`):** Bắt buộc **CC tóm tắt ngắn** với mọi tin mức `HIGH` / `URGENT` hoặc việc cần sếp duyệt.

## 2. Mẫu bàn giao ngắn gọn (ghi vào `handoff_log.md`)

```text
[YYYY-MM-DD HH:MM] [MỨC: LOW|NORMAL|HIGH|URGENT] <TỪ_PHÒNG> -> <TỚI_PHÒNG>
Tóm tắt: <1-2 câu ngắn gọn, không dán log dài>
Đính kèm: <đường dẫn file trong output/ hoặc link nguồn hạng A/B>
Yêu cầu: <việc cụ thể phòng nhận cần làm>
Trạng thái: OPEN | IN_PROGRESS | DONE
```

## 3. Quy tắc chống nhiễu & tiết kiệm token
- Không gửi chéo tin chưa kiểm chứng (**hạng C/F**) từ phòng `05` sang phòng khác.
- Chỉ truyền **tóm tắt + đường dẫn file**, không copy nguyên văn báo cáo dài.
- Khi **sếp** giao việc liên phòng tại hội thoại **Babi**, Babi tra `registry.json` để điều phối đúng phòng và tổng hợp lại kết quả cuối cho sếp.
