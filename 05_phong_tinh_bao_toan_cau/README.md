# Phòng Tình Báo Toàn Cầu & Kiểm Chứng

Thu thập thông tin thế giới (**chính trị, tiền tệ, vĩ mô, sự kiện tác động lớn**) từ đa nguồn & mạng xã hội, **kiểm chứng chéo nghiêm ngặt** để loại bỏ tin sai lệch.

## Danh sách nhân sự (6 vị trí)

| Cấp | ID | Họ tên | Vai trò | Model AI | Kỹ năng | Ghi chú |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **L4** | `intel_lead` | Bảo Minh | Intel Head | `gemini-4-neon` (`high`) | investigate-and-fact-check (evidence register & duyệt nguồn), superpowers (systematic-debugging, review), PPT (Bản tin chiến lược tuần) | Điều phối ưu tiên tin nóng, duyệt cuối bản tin trước khi gửi Babi → sếp và chuyển cảnh báo tiền tệ sang phòng Ngoại hối. |
| **L3** | `geo_analyst` | Hoàng Quân | Geopolitics | `gemini-helium` (`high`) | osint-skills (geolocate, chronolocate, attribute-claims), Word (Hồ sơ địa chính trị) | Theo dõi chính trị quốc tế, xung đột, bầu cử, trừng phạt, thương mại và phát biểu lãnh đạo có sức ảnh hưởng lớn. |
| **L3** | `macro_currency_scout` | Thùy Dương | Macro & FX News | `gemini-helium` (`high`) | trading-skills (event-risk checklist), Excel (Bảng theo dõi lãi suất, CPI, DXY, vàng, BTC) | Theo dõi Fed/ECB/BOJ/SBV, lạm phát, lãi suất, USD, vàng, dầu mỏ, crypto & dòng vốn toàn cầu. |
| **L3** | `social_osint` | Đức Anh | Social OSINT | `gemini-helium` (`medium`) | osint-skills (archive-evidence, verify-image), graphify (liên kết nguồn & dòng lan truyền) | Quét tín hiệu sớm trên X/Twitter, Reddit, Telegram công khai, YouTube & diễn đàn; lưu bằng chứng gốc trước khi chuyển kiểm chứng. |
| **L3** | `fact_checker` | Minh Khuê | Fact-Checker | `gemini-helium` (`high`) | investigate-and-fact-check (claim-by-claim audit, giả thuyết thay thế), osint-skills (verify-image, attribute-claims), Excel (Sổ đăng ký bằng chứng & chấm điểm độ tin cậy) | Đối chiếu tối thiểu 2–3 nguồn độc lập uy tín (Reuters, AP, Bloomberg, trang chính thức). Chặn tin giả, deepfake, clickbait. |
| **L2** | `intel_briefing` | Gia Hân | Briefing Ops | `gemini-4-hydrogen` (`low`) | Word (Bản tin điều hành ngắn gọn), Excel (Nhật ký sự kiện theo mức tác động), PPT (Slide tóm tắt nhanh) | Tổng hợp bản tin phân loại tác động (Thấp/Trung bình/Cao/Khẩn cấp), gắn link nguồn gốc rõ ràng trước khi trình Babi. |

## Đầu ra riêng của phòng

Lưu toàn bộ file làm việc, báo cáo và sổ bằng chứng của phòng này tại `05_phong_tinh_bao_toan_cau/output/` (tách biệt hoàn toàn khỏi các phòng khác).
