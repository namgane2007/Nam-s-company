# Phòng Văn Phòng Video AI

Sản xuất video AI hoạt hình nhân vật (C01–C04+) có cử động animation, bối cảnh, ngữ điệu & phụ đề động; xuất bản YouTube/Shorts, TikTok & Facebook Reels và phối hợp Phòng 06 (Marketing) để bật kiếm tiền.

## Danh sách nhân sự (8 vị trí)

| Cấp | ID | Họ tên | Vai trò | Model AI | Báo cáo cho | Kỹ năng | Ghi chú |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **L4** | `video_lead` | Anh Tuấn | Video Head | `gemini-4-neon` (`high`) | `ceo` | PPT (Kế hoạch kênh), Excel (Theo dõi ROI/KPI video), superpowers (writing-skills, review), youtube-skills (chiến lược CTR & retention), ShotDirector (đa góc máy & chuyển cảnh điện ảnh) | Điều phối sản xuất video AI trên YouTube, YouTube Shorts, TikTok & Facebook Reels; phối hợp trực tiếp với Phòng 06 (mkt_lead) để tối ưu doanh thu. |
| **L3** | `production_mgr` | Hải Đăng | Prod Mgr | `gemini-helium` (`high`) | `video_lead` | remotion-skills (duyệt pipeline code video), GPT-code-video-skills (duyệt VIDEO.md), claude-animated-shorts (2D character trong thế giới 3D: Three.js + Remotion) | Quản lý khâu ý tưởng & sản xuất: video_scout, video_reverse, video_director. |
| **L3** | `distribution_mgr` | Thu Trang | Growth Mgr | `gemini-helium` (`high`) | `video_lead` | youtube-skills (duyệt CTR, hook & lịch đăng), Excel (theo dõi RPM & doanh thu), anthropic-skills/webapp-testing (kiểm thử scene web/Remotion trước xuất bản) | Quản lý khâu hậu kỳ & kiếm tiền: video_editor, video_growth. |
| **L3** | `video_scout` | Minh Thư | Skill Scout | `gemini-helium` (`medium`) | `production_mgr` | Excel (Bảng xếp hạng trend & RPM), graphify (lọc & liên kết skill), claude-video (/watch: tải video, tách frame, transcript học trend) | Săn trend YouTube/TikTok & tra cứu 662 skill an toàn (SAFE) bằng scripts/query_skills.py + resources/skills_catalog.json. |
| **L3** | `video_reverse` | Trung Kiên | Video Probe | `gemini-helium` (`high`) | `production_mgr` | Word (Hồ sơ VIDEO.md 4 tầng), PPT (Phân tích khung hình/shot), rea-video (reverse-engineer từng shot sang VIDEO.md), claude-video (/watch phân tích video mẫu) | Bóc tách video viral mẫu (cắt shot, keyframe, phản suy luận prompt, 4 tầng VIDEO.md) bằng scripts/reverse_video_probe.py. |
| **L3** | `video_director` | Phương Nhi | AI Director | `gemini-helium` (`high`) | `production_mgr` | PPT (Storyboard), Word (Kịch bản quay/dựng), ui-ux-pro-max (design system), ponytail (code gọn), remotion-skills (code video React, animation, captions), Character Bible (C01–C04+, animation, voice, scene), claude-animated-shorts (2D trong 3D world — Three.js + Remotion), threejs-skills (scene, camera, light, material, geometry 3D), ShotDirector (multi-shot & chuyển cảnh điện ảnh) | Đạo diễn kịch bản phân vai nhân vật C01–C04+ (character_bible.md), cử động animation, hoạt ảnh, bối cảnh & ngữ điệu giọng nói từng nhân vật. |
| **L2** | `video_editor` | Hoàng Long | Short Editor | `gemini-4-hydrogen` (`medium`) | `distribution_mgr` | ui-ux-pro-max (UX & tương phản), remotion-skills (render 16:9 & 9:16, phụ đề tự động), Facebook Reels & YouTube Shorts (9:16, phụ đề động), anthropic-skills/webapp-testing (test render Remotion/Three.js) | Cắt dựng & xuất 4 định dạng: YouTube dài (16:9), YouTube Shorts (9:16), TikTok (9:16), Facebook Reels (9:16) kèm phụ đề động & nhạc sạch bản quyền. |
| **L2** | `video_growth` | Mai Chi | Monetize Ops | `gemini-4-hydrogen` (`low`) | `distribution_mgr` | Excel (Lịch đăng & doanh thu affiliate/ads), youtube-skills (tiêu đề CTR cao, hook 3s, metadata Shorts), Checklist bật kiếm tiền (YT YPP, TikTok, FB Reels) | Quản lý lịch đăng 3 kênh riêng (YouTube/Shorts, TikTok, Facebook Reels), checklist bật kiếm tiền & phối hợp SEO/A-B test với Phòng 06. |

## Tài sản & Tài liệu riêng

- `characters/` — 4 nhân vật gốc (`Bơ`, `Bắp`, `Tí Đỏ`, `Bin Kính`) & `character_bible.md`
- `blender/` — Bộ dựng cảnh 3D Blender & procedural textures
- `video_skills_ref.md` — Quy trình sản xuất 3D/AI & toàn bộ skill cục bộ (`skills/`)
- `output/` — Lưu toàn bộ video/kịch bản/báo cáo riêng của phòng
