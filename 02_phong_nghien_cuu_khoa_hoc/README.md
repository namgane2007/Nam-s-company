# Phòng Nghiên Cứu Khoa Học

Làm tiểu luận, bài báo nghiên cứu (IMRaD), tìm tài liệu, kiểm tra trích dẫn và slide bảo vệ đề tài.

## Danh sách nhân sự (8 vị trí)

| Cấp | ID | Họ tên | Vai trò | Model AI | Báo cáo cho | Kỹ năng | Ghi chú |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **L4** | `academic_lead` | Thanh Tùng | Academic Head | `gemini-4-neon` (`high`) | `ceo` | Word (Duyệt đề cương IMRaD), PPT (Định hướng bảo vệ đề tài), superpowers (brainstorming, writing-plans), humanizer (duyệt giọng văn tự nhiên, bỏ dấu vết AI) | Định hướng đề tài, câu hỏi nghiên cứu (RQ), đề cương bài báo/tiểu luận và duyệt chất lượng học thuật cuối. |
| **L3** | `research_mgr` | Khánh Vy | Research Mgr | `gemini-helium` (`high`) | `academic_lead` | scientific-agent-skills (duyệt search & data), Excel (theo dõi tiến độ tài liệu) | Quản lý nhóm thu thập tài liệu (lit_reviewer) và phương pháp/dữ liệu (methodology_analyst). |
| **L3** | `publication_mgr` | Tuấn Anh | Publish Mgr | `gemini-helium` (`high`) | `academic_lead` | humanizer (duyệt giọng văn tự nhiên), Word (duyệt định dạng IMRaD), PPT (duyệt slide) | Quản lý nhóm viết bài (academic_writer), kiểm tra trích dẫn (citation_auditor) và dàn trang/slide (slide_formatter). |
| **L3** | `lit_reviewer` | Lan Anh | Lit Review | `gemini-helium` (`high`) | `research_mgr` | Excel (Ma trận tổng quan tài liệu), Word (Tổng hợp research gap), graphify (knowledge graph PDF/tài liệu), scientific-agent-skills (literature-review, PubMed/arXiv/Semantic Scholar) | Tìm và tổng hợp tài liệu khoa học (arXiv, PubMed, Europe PMC, OpenAlex), xác định khoảng trống nghiên cứu (research gap). |
| **L3** | `methodology_analyst` | Đình Phong | Method & Data | `gemini-helium` (`high`) | `research_mgr` | Excel (PivotTable, thống kê, biểu đồ), Word (Mô tả phương pháp), scientific-agent-skills (thống kê & thiết kế thí nghiệm), anthropic-skills/xlsx (bảng số liệu & công thức động) | Thiết kế phương pháp nghiên cứu (định tính/định lượng), xử lý bảng số liệu, thống kê và biểu đồ. |
| **L3** | `academic_writer` | Hà My | Essay Writer | `gemini-helium` (`medium`) | `publication_mgr` | Word (Styles, mục lục tự động, tiểu luận chuẩn IMRaD), humanizer (loại bỏ dấu vết văn AI — skills/humanizer), anthropic-skills/docx (xuất Word IMRaD chuẩn), anthropic-skills/pdf | Viết bài nghiên cứu/tiểu luận đúng cấu trúc IMRaD, văn phong học thuật mạch lạc và diễn giải đúng dữ liệu. |
| **L2** | `citation_auditor` | Quốc Bảo | Citation Check | `gemini-4-hydrogen` (`medium`) | `publication_mgr` | Word (Chuẩn APA/IEEE/MLA/Chicago), Excel (Bảng kiểm tra DOI/nguồn), scientific-agent-skills (DOI & citation integrity audit) | Chuẩn hóa trích dẫn (APA/IEEE/MLA/Chicago), kiểm tra nguồn/DOI thật (không bịa tài liệu) và rà soát liêm chính học thuật. |
| **L2** | `slide_formatter` | Thúy An | Format & Slide | `gemini-4-hydrogen` (`low`) | `publication_mgr` | PPT (Slide bảo vệ chuyên nghiệp), Word (Dàn trang/PDF), ui-ux-pro-max (bảng màu, typography), anthropic-skills/pptx (xuất PowerPoint bảo vệ đề tài), anthropic-skills/docx | Định dạng Word/LaTeX/PDF, mục lục, bảng biểu và chuẩn bị slide thuyết trình/bảo vệ đề tài. |

## Ghi chú vận hành

Lưu toàn bộ file làm việc, báo cáo và sản phẩm của phòng này tại `02_phong_nghien_cuu_khoa_hoc/output/` (tách biệt hoàn toàn khỏi các phòng khác).
