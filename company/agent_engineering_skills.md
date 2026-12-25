# Cẩm Nang 5 Bộ Skill Kỹ Thuật & Quy Trình AI Agent

Tổng hợp và áp dụng trực tiếp vào **Công ty AI Agent của Nam (CreatorPilot AI)** từ 5 kho mã nguồn mở trên GitHub.

---

## 1. `ponytail` — Tư duy Senior Dev tối giản (tối ưu code & token)
- **Nguồn:** https://github.com/DietrichGebert/ponytail
- **Triết lý:** *"Code tốt nhất là code bạn không phải viết."*
- **Thang tối giản 7 bậc (dừng ngay ở bậc đầu tiên giải quyết được việc):**
  1. Có thật sự cần tồn tại không? (YAGNI)
  2. Đã có sẵn trong codebase chưa? (tái sử dụng)
  3. Thư viện chuẩn (stdlib) làm được không?
  4. Tính năng gốc của nền tảng làm được không?
  5. Thư viện đã cài sẵn giải quyết được không? (không cài thêm gói mới chỉ vì vài dòng)
  6. Có làm gọn trong 1 dòng rõ nghĩa không?
  7. Chỉ khi đó mới viết lượng code tối thiểu chạy đúng.
- **KHÔNG BAO GIỜ cắt bỏ:** kiểm tra dữ liệu biên (validation), xử lý lỗi, bảo mật, chống mất dữ liệu, accessibility và kiểm thử.
- **Áp dụng cho:** `developer`, `ceo`, `babi`, `video_director`.

---

## 2. `ui-ux-pro-max-skill` — Design Intelligence đa nền tảng
- **Nguồn:** https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- **Cốt lõi:** Tra cứu cục bộ (BM25, offline) gồm ~79 phong cách UI, ~192 bảng màu, ~74 cặp font, ~119 quy tắc UX và hướng dẫn cho ~22 stack (React, Next.js, Tailwind, Flutter, SwiftUI...).
- **Quy trình áp dụng:**
  1. Trước khi dựng giao diện/landing page/slide, tạo **`design-system/<project>/MASTER.md`** (bảng màu, cặp font, bố cục, anti-patterns).
  2. Các trang con kế thừa từ `MASTER.md` để giữ tính đồng nhất thương hiệu.
- **Áp dụng cho:** `developer`, `writer`, `video_director`, `video_editor`, `slide_formatter`.

---

## 3. `graphify` — Knowledge Graph cho Codebase & Tài liệu
- **Nguồn:** https://github.com/Graphify-Labs/graphify
- **Cốt lõi:** Phân tích AST cục bộ (Tree-sitter, không cần vector store) để biến code, docs, SQL, config và PDF thành **đồ thị tri thức truy vấn được** — mỗi cạnh liên kết đều giải thích rõ lý do.
- **Lợi ích:** Giảm mạnh token khi làm việc với dự án lớn, xác định chính xác *caller* và *blast radius* trước khi sửa code hoặc review PR.
- **Áp dụng cho:** `developer`, `researcher`, `lit_reviewer`, `video_scout`.

---

## 4. `addyosmani/agent-skills` — Quy trình kỹ thuật chuẩn Production
- **Nguồn:** https://github.com/addyosmani/agent-skills
- **Chu trình SDLC bắt buộc:**
  `Define (/spec)` → `Plan (/plan)` → `Build (/build)` → `Verify (/test)` → `Review (/review)` → `Ship (/ship)`
- **Kỷ luật chất lượng:** Luôn có cổng kiểm tra (quality gate) và chống ngụy biện (*anti-rationalization* — không tự ý bỏ test hoặc đoán yêu cầu).
- **Áp dụng cho:** `developer`, `ceo`, `babi`, `forex_risk`.

---

## 5. `obra/superpowers` — Khung phương pháp làm việc cho AI Agent
- **Nguồn:** https://github.com/obra/superpowers
- **Bộ kỹ năng nòng cốt:**
  - `brainstorming` — Hỏi làm rõ yêu cầu & ràng buộc trước khi làm.
  - `writing-plans` & `executing-plans` — Chia nhỏ kế hoạch rõ ràng từng bước.
  - `test-driven-development` — Red → Green → Refactor (viết test trước khi code).
  - `systematic-debugging` — Điều tra nguyên nhân gốc trước khi vá lỗi.
  - `requesting-code-review` — Tự rà soát & review chéo trước khi bàn giao.
  - `writing-skills` — Đóng gói quy trình lặp lại thành skill mới.
- **Áp dụng cho:** Toàn bộ cấp điều hành & trưởng khối (`babi`, `ceo`, `developer`, `academic_lead`, `forex_lead`, `video_lead`).
