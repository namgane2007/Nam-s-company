# Công ty AI Agent của Nam

Cấu trúc **đa dự án tách biệt hoàn toàn** theo **nhánh Git (branch)** trong repo `namgane2007/Nam-s-company`.
Mỗi nhánh chuyên ngành chỉ nạp văn phòng Chủ tịch + đúng phòng đó để **luôn gọn dưới 20.000 ký tự**, tối ưu token và tách bạch dữ liệu.

## 7 thư mục dự án con (nhánh `main` là hub điều phối — 49 vị trí)

| Thư mục | Nhánh Git chuyên ngành | Vai trò |
| :--- | :--- | :--- |
| `00_van_phong_chu_tich/` | *(có trên mọi nhánh)* | Nam (`OWNER`), Babi (`Thư ký L5`), Minh Anh (`CEO L5`), Bảo Ngọc (`Ops & Cost QA L4`), điều lệ, `memory.md` |
| `01_phong_saas_ky_thuat/` | `saas-ky-thuat` | SaaS & Kỹ thuật (4 nhân sự: thêm `qa_security` + 6 skill dev/security) |
| `02_phong_nghien_cuu_khoa_hoc/` | `nghien-cuu-khoa-hoc` | Nghiên cứu khoa học, tiểu luận, trích dẫn, slide (8 nhân sự, 2 Manager + `humanizer`, `scientific-agent-skills`) |
| `03_phong_ngoai_hoi_exness/` | `ngoai-hoi-exness` | Ngoại hối, Buy/Sell, rủi ro, công cụ Exness (9 nhân sự, 2 Manager + `trading-skills`) |
| `04_phong_video_ai/` | `video-ai` | Video AI YouTube & TikTok (8 nhân sự, 2 Manager + `GPT-code-video-skills`, `remotion-skills`, `youtube-skills`) |
| `05_phong_tinh_bao_toan_cau/` | `tinh-bao-toan-cau` | Tình báo toàn cầu: chính trị, tiền tệ, mạng xã hội & kiểm chứng tin (8 nhân sự, 2 Manager + `osint-skills`, `investigate-and-fact-check`) |
| `06_phong_marketing/` | `marketing` | Marketing, SEO/AI-SEO, pricing, A/B testing, đăng bài & phát triển sản phẩm (8 nhân sự, 2 Manager + `marketingskills`, `seo-audit-skill`) |

## Cách làm việc đúng chuyên ngành & phối hợp giữa các nhánh

```powershell
# Chuyển vào đúng nhánh chuyên ngành (mỗi nhánh < 20.000 ký tự):
git checkout saas-ky-thuat
git checkout nghien-cuu-khoa-hoc
git checkout ngoai-hoi-exness
git checkout video-ai
git checkout tinh-bao-toan-cau
git checkout marketing

# Quay lại hub tổng để Babi tổng hợp / phối hợp nhiều phòng:
git checkout main

# Kiểm tra JSON, sinh lại README & đồng bộ cả 6 nhánh Git:
python 00_van_phong_chu_tich/sync_company.py --branches
```

- **Quy chuẩn chất lượng bắt buộc:** Xem `00_van_phong_chu_tich/quality_gates.md` (chống làm đối phó, kiểm tra thực tế trước khi bàn giao).

- Khi hoàn thành việc ở 1 nhánh, ghi tóm tắt kết quả vào `00_van_phong_chu_tich/memory.md` (nếu có bài học mới) và báo cáo qua **Thư ký Babi**.
- **Giao tiếp liên phòng:** Mọi nhánh dùng chung kênh `00_van_phong_chu_tich/comms/` (`protocol.md`, `registry.json`, `handoff_log.md`).
- Kho skill tải cục bộ nằm tại `skills/` (đã đưa vào `.gitignore` để không làm nặng repo).
