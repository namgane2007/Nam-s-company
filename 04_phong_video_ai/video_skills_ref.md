# Mapping nhánh Văn Phòng Video AI ↔ `zhenbai123/GPT-code-video-skills`

Nguồn skill: https://github.com/zhenbai123/GPT-code-video-skills (Giấy phép MIT)

## Phân vai theo thành phần trong repo

| Nhân sự | Cấp | Model | Thành phần repo sử dụng | Mục tiêu kiếm tiền YouTube / TikTok |
| :--- | :--- | :--- | :--- | :--- |
| **Anh Tuấn (`video_lead`)** | L4 | `gemini-4-neon · high` | `SKILL.md` (3-mode routing SOP) | Điều phối ý tưởng → sản xuất → duyệt chất lượng → xuất bản. |
| **Minh Thư (`video_scout`)** | L3 | `gemini-helium · medium` | `scripts/query_skills.py`, `resources/skills_catalog.json`, `references/00-benchmarks-and-opus-showcase.md` | Chọn nhanh skill tốt nhất & gắn nhãn `SAFE` trong 662 skill. |
| **Trung Kiên (`video_reverse`)** | L3 | `gemini-helium · high` | `scripts/reverse_video_probe.py`, `VIDEO.md` 4 tầng | Bóc tách video viral mẫu thành shot, keyframe & prompt tái tạo. |
| **Phương Nhi (`video_director`)** | L3 | `gemini-helium · high` | `references/03-explainers.md`, `06-code-renderers.md`, `07-stories-and-animation.md`, `09-ai-generation.md` | Đạo diễn & dựng video giải thích/hoạt hình/AI (Manim, Three.js, Canvas...). |
| **Hoàng Long (`video_editor`)** | L2 | `gemini-4-hydrogen · medium` | `references/04-editing.md`, `05-shorts-and-social.md`, `08-audio-and-soundtrack.md` | Cắt dọc TikTok/Shorts, video dài YouTube, chèn phụ đề & nhạc nền. |
| **Mai Chi (`video_growth`)** | L2 | `gemini-4-hydrogen · low` | `references/02-promo-and-demos.md`, `10-workflow-automation.md` | Tự động hóa lịch đăng, SEO, affiliate & tối ưu doanh thu kênh. |

## Quy trình tạo dòng lợi nhuận đề xuất

1. `video_scout` chọn ngách RPM cao & skill `SAFE` phù hợp từ 662 skill.
2. `video_reverse` bóc tách 1–3 video đang viral bằng `reverse_video_probe.py` → xuất cấu trúc `VIDEO.md` 4 tầng.
3. `video_director` dựng video gốc (hoạt hình code, explainer, demo sản phẩm) dựa trên cấu trúc đó.
4. `video_editor` xuất đồng thời 1 bản ngang **YouTube (16:9)** + 2–3 clip dọc **TikTok/Shorts (9:16)**.
5. `video_growth` gắn tiêu đề SEO, CTA affiliate/sản phẩm số và theo dõi hiệu suất.
6. `video_lead` duyệt chất lượng trước khi đăng lên kênh.
