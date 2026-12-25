# Quy trình nhánh Nghiên Cứu Khoa Học & Học Thuật

Phục vụ học tập: **nghiên cứu khoa học, viết tiểu luận, tổng quan tài liệu (literature review), kiểm tra trích dẫn, và làm slide thuyết trình/bảo vệ đề tài**.

## Đội ngũ & Phân tầng Model AI

| Nhân sự | Cấp | Model | Nhiệm vụ chính |
| :--- | :--- | :--- | :--- |
| **Thanh Tùng (`academic_lead`)** | L4 | `gemini-4-neon · high` | Chốt đề tài, câu hỏi nghiên cứu (RQ), đề cương & duyệt chất lượng cuối. |
| **Lan Anh (`lit_reviewer`)** | L3 | `gemini-helium · high` | Tìm & tổng hợp bài báo (arXiv, PubMed, Europe PMC, OpenAlex), tìm research gap. |
| **Đình Phong (`methodology_analyst`)** | L3 | `gemini-helium · high` | Thiết kế phương pháp nghiên cứu (định tính/định lượng), phân tích số liệu & biểu đồ. |
| **Hà My (`academic_writer`)** | L3 | `gemini-helium · medium` | Viết bản nháp bài báo/tiểu luận chuẩn IMRaD, văn phong học thuật rõ ràng. |
| **Quốc Bảo (`citation_auditor`)** | L2 | `gemini-4-hydrogen · medium` | Chuẩn hóa trích dẫn (APA/IEEE/MLA/Chicago), xác minh DOI/nguồn thật & rà đạo văn. |
| **Thúy An (`slide_formatter`)** | L2 | `gemini-4-hydrogen · low` | Định dạng Word/LaTeX/PDF, bảng biểu, mục lục & slide thuyết trình. |

## Quy trình 6 bước chuẩn học thuật

1. `academic_lead`: Xác định đề tài, phạm vi, câu hỏi nghiên cứu và lập dàn ý (IMRaD hoặc cấu trúc tiểu luận).
2. `lit_reviewer`: Thu thập nguồn học thuật uy tín (ưu tiên DOI, tạp chí phản biện) và tóm tắt khoảng trống nghiên cứu.
3. `methodology_analyst`: Đề xuất phương pháp nghiên cứu, tiêu chí chọn mẫu, kiểm chứng số liệu & tạo bảng/biểu đồ.
4. `academic_writer`: Viết từng phần mạch lạc, gắn đúng citation cho từng nhận định, sau đó rà bằng **`humanizer`** (`skills/humanizer/SKILL.md`) để loại bỏ dấu vết văn AI và giữ giọng văn tự nhiên.
5. `citation_auditor`: Kiểm tra chéo 100% tài liệu tham khảo (không bịa nguồn), chuẩn hóa APA/IEEE/MLA, rà lỗi paraphrase.
6. `slide_formatter`: Hoàn thiện bản Word/PDF/LaTeX và tóm tắt thành slide thuyết trình dễ hiểu.

## Skill bổ trợ riêng của phòng
- **`blader/humanizer`** (`skills/humanizer/` — https://github.com/blader/humanizer): Loại bỏ các dấu hiệu văn bản do AI tạo ra trước khi `academic_lead` duyệt bản cuối.
