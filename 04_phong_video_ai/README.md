# Phòng Văn Phòng Video AI

Sản xuất video AI kiếm tiền trên YouTube & TikTok, tận dụng kho skill GPT-code-video-skills.

## Danh sách nhân sự

| Cấp | ID | Họ tên | Vai trò | Model AI | Kỹ năng | Ghi chú |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **L4** | `video_lead` | Anh Tuấn | Video Head | `gemini-4-neon` (`high`) | PPT (Kế hoạch kênh), Excel (Theo dõi ROI/KPI video), superpowers (writing-skills, review), youtube-skills (chiến lược CTR & retention) | Điều phối sản xuất video kiếm tiền YouTube & TikTok theo 3 chế độ trong SKILL.md (chọn skill, reverse-engineer video mẫu, đạo diễn animation bằng code). |
| **L3** | `video_scout` | Minh Thư | Skill Scout | `gemini-helium` (`medium`) | Excel (Bảng xếp hạng trend & RPM), graphify (lọc & liên kết skill) | Săn trend YouTube/TikTok & tra cứu 662 skill an toàn (SAFE) bằng scripts/query_skills.py + resources/skills_catalog.json. |
| **L3** | `video_reverse` | Trung Kiên | Video Probe | `gemini-helium` (`high`) | Word (Hồ sơ VIDEO.md 4 tầng), PPT (Phân tích khung hình/shot) | Bóc tách video viral mẫu (cắt shot, keyframe, phản suy luận prompt, 4 tầng VIDEO.md) bằng scripts/reverse_video_probe.py. |
| **L3** | `video_director` | Phương Nhi | AI Director | `gemini-helium` (`high`) | PPT (Storyboard), Word (Kịch bản quay/dựng), ui-ux-pro-max (design system), ponytail (code gọn), remotion-skills (code video React, animation, captions) | Đạo diễn kịch bản & dựng video bằng code/AI (references/03-explainers, 06-code-renderers, 07-stories-and-animation, 09-ai-generation). |
| **L2** | `video_editor` | Hoàng Long | Short Editor | `gemini-4-hydrogen` (`medium`) | ui-ux-pro-max (UX & tương phản), remotion-skills (render 16:9 & 9:16, phụ đề tự động) | Cắt dựng YouTube dài & TikTok/Shorts dọc, phụ đề & nhạc nền (references/04-editing, 05-shorts-and-social, 08-audio-and-soundtrack). |
| **L2** | `video_growth` | Mai Chi | Monetize Ops | `gemini-4-hydrogen` (`low`) | Excel (Lịch đăng & doanh thu affiliate/ads), youtube-skills (tiêu đề CTR cao, hook 3s, metadata Shorts) | Tối ưu hook 3s, tiêu đề SEO, lịch đăng tự động & dòng lợi nhuận YouTube/TikTok (references/02-promo-and-demos, 10-workflow-automation). |

## Đầu ra riêng của phòng

Lưu toàn bộ file làm việc, báo cáo và sản phẩm của phòng này tại `04_phong_video_ai/output/` (tách biệt hoàn toàn khỏi các phòng khác).
