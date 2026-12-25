# Quy Trình Văn Phòng Video AI — 3D Story Shorts, Giải Trí & Đa Nền Tảng

## Kho skill cục bộ của Phòng 04 (`skills/` — 0 token *Trình bổ trợ* toàn cục)
- **`claude-animated-shorts`** (`mromidev/claude-animated-shorts`): Dựng video hoạt hình ngắn viral (**nhân vật 2D trong thế giới 3D**) bằng **Three.js + Remotion**.
- **`threejs-skills`** (`full-stack-skills/threejs-skills`): Thiết kế cảnh 3D, camera, ánh sáng, vật liệu & geometry.
- **`ShotDirector`** (`UknowSth/ShotDirector`): Điều phối **đa góc máy (multi-shot)** & chuyển cảnh điện ảnh.
- **`claude-video`** (`bradautomates/claude-video`): Xem, tải, tách frame & chép lời video mẫu (`/watch`).
- **`rea-video`** (`JuneYaooo/rea-video`): Bóc tách từng shot video mẫu sang chuẩn `VIDEO.md` để tái tạo.
- **`anthropic-skills/webapp-testing`** (`anthropics/skills`): Kiểm thử tự động scene web/Remotion/Three.js trước khi xuất bản.
- Kết hợp cùng: `GPT-code-video-skills`, `remotion-skills`, `youtube-skills`.
- **Kho video mẫu gốc đã kết nối:** `C:\Project\references` → xem `04_phong_video_ai/references_index.md` & `references_config.json`.
- **Kho giọng AI & SFX đã kết nối:** `C:\Project\voices_ai` → xem `04_phong_video_ai/voices_index.md` & `voices_config.json`.

## 2 Mảng kênh & Chuẩn sản xuất
1. **Kênh Giải Trí:** Hoạt hình 3D phong cách Roblox / 2D-in-3D (*storytime*, *plot twist*, hài hước, cắt cảnh 2–4s).
2. **Kênh Kiến Thức & Tin Nhanh:** Giải mã tâm lý, tài chính, công nghệ, tin hạng `A` từ phòng `05`.
- **Giọng AI Neural miễn phí (`edge-tts`):** Tốc độ nhanh mượt **`~1.15x`** (`rate="+12%"`..`"+18%"`).
- **Animation có hồn & bối cảnh thật:** Tay, chân, lip-sync, chớp mắt, đạo cụ tương tác, nhà/đồng ruộng/xưởng đá (`blender/` & `Three.js`).
- **Phụ đề nổi:** Chữ trắng đậm viền đen kiểu *`từng lạng`*, đặt trong vùng an toàn `9:16`.
- **Xuất bản 3 nền tảng (phối hợp `06_phong_marketing`):** YouTube / Shorts (`16:9` & `9:16`), TikTok (`9:16`), Facebook Reels (`9:16`).
