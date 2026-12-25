# Phòng Văn Phòng Video AI

Sản xuất video AI kiếm tiền trên YouTube & TikTok, tận dụng kho skill GPT-code-video-skills.

## Danh sách nhân sự (8 vị trí)

| Cấp | ID | Họ tên | Vai trò | Model AI | Báo cáo cho | Kỹ năng | Ghi chú |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **L4** | `video_lead` | Anh Tuấn | Video Head | `gemini-4-neon` (`high`) | `ceo` | PPT (Kế hoạch kênh), Excel (Theo dõi ROI/KPI video), superpowers (writing-skills, review), youtube-skills (chiến lược CTR & retention) | Điều phối sản xuất video kiếm tiền YouTube & TikTok theo 3 chế độ trong SKILL.md (chọn skill, reverse-engineer video mẫu, đạo diễn animation bằng code). |
| **L3** | `production_mgr` | Hải Đăng | Prod Mgr | `gemini-helium` (`high`) | `video_lead` | remotion-skills (duyệt pipeline code video), GPT-code-video-skills (duyệt VIDEO.md) | Quản lý khâu ý tưởng & sản xuất: video_scout, video_reverse, video_director. |
| **L3** | `distribution_mgr` | Thu Trang | Growth Mgr | `gemini-helium` (`high`) | `video_lead` | youtube-skills (duyệt CTR, hook & lịch đăng), Excel (theo dõi RPM & doanh thu) | Quản lý khâu hậu kỳ & kiếm tiền: video_editor, video_growth. |
| **L3** | `video_scout` | Minh Thư | Skill Scout | `gemini-helium` (`medium`) | `production_mgr` | Excel (Bảng xếp hạng trend & RPM), graphify (lọc & liên kết skill) | Săn trend YouTube/TikTok & tra cứu 662 skill an toàn (SAFE) bằng scripts/query_skills.py + resources/skills_catalog.json. |
| **L3** | `video_reverse` | Trung Kiên | Video Probe | `gemini-helium` (`high`) | `production_mgr` | Word (Hồ sơ VIDEO.md 4 tầng), PPT (Phân tích khung hình/shot) | Bóc tách video viral mẫu (cắt shot, keyframe, phản suy luận prompt, 4 tầng VIDEO.md) bằng scripts/reverse_video_probe.py. |
| **L3** | `video_director` | Phương Nhi | AI Director | `gemini-helium` (`high`) | `production_mgr` | PPT (Storyboard), Word (Kịch bản quay/dựng), ui-ux-pro-max (design system), ponytail (code gọn), remotion-skills (code video React, animation, captions) | Đạo diễn kịch bản & dựng video bằng code/AI (references/03-explainers, 06-code-renderers, 07-stories-and-animation, 09-ai-generation). |
| **L2** | `video_editor` | Hoàng Long | Short Editor | `gemini-4-hydrogen` (`medium`) | `distribution_mgr` | ui-ux-pro-max (UX & tương phản), remotion-skills (render 16:9 & 9:16, phụ đề tự động) | Cắt dựng YouTube dài & TikTok/Shorts dọc, phụ đề & nhạc nền (references/04-editing, 05-shorts-and-social, 08-audio-and-soundtrack). |
| **L2** | `video_growth` | Mai Chi | Monetize Ops | `gemini-4-hydrogen` (`low`) | `distribution_mgr` | Excel (Lịch đăng & doanh thu affiliate/ads), youtube-skills (tiêu đề CTR cao, hook 3s, metadata Shorts) | Tối ưu hook 3s, tiêu đề SEO, lịch đăng tự động & dòng lợi nhuận YouTube/TikTok (references/02-promo-and-demos, 10-workflow-automation). |

## Đầu ra riêng của phòng

Lưu toàn bộ file làm việc, báo cáo và sản phẩm của phòng này tại `04_phong_video_ai/output/` (tách biệt hoàn toàn khỏi các phòng khác).
