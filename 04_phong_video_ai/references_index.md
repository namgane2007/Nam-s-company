# Kho Video Tham Khảo — Kết Nối `C:\Project\references`

Thư mục video mẫu gốc nằm **ngoài repo Git** tại **`C:\Project\references`** (tránh làm nặng GitHub), được kết nối trực tiếp với **`04_phong_video_ai`** (`video_scout`, `video_reverse`, `video_director`, `production_mgr`).

## Danh sách 3 video mẫu hiện có

| File | Độ phân giải | FPS | Thời lượng | Dung lượng | Ảnh mẫu đã tách |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `dad.mp4` | `576×1024` (`9:16`) | `30` | **`2:40`** (`160,3s`) | `31,08 MB` | `output/reference_breakdowns/dad_sample.png` |
| `Download (1).mp4` | `576×1024` (`9:16`) | `30` | **`2:45`** (`164,8s`) | `45,72 MB` | `output/reference_breakdowns/download1_sample.png` |
| `Download.mp4` | `576×1024` (`9:16`) | `30` | **`2:36`** (`156,0s`) | `34,36 MB` | `output/reference_breakdowns/download_sample.png` |

## Quy chuẩn rút ra từ 3 ảnh mẫu đã phân tích (`@rotoichoi` style)
- **Định dạng:** Dọc **`9:16`**, **`30 fps`**, **`H.264 + AAC`**, dài **`2:30 – 2:50`** (`156–165s`).
- **Mỹ thuật 3D:** Nhân vật khối kiểu **Roblox** mặc đồ/tóc/phụ kiện riêng + **mặt 2D biểu cảm lớn** (mắt to trắng, lông mày, cười nhắm mắt, sốc) trong **bối cảnh 3D có chiều sâu & biển hiệu** (chợ thị trấn, nhà, cây xanh, phố xá, đèn đường).
- **Góc máy điện ảnh:** Xen kẽ góc thấp (*low-angle*), góc qua vai (*over-the-shoulder*), toàn cảnh bước đi.
- **Phụ đề:** **2–3 chữ/cụm**, chữ trắng đậm viền đen đặt giữa-dưới (`gặp nhau`, `trong lòng`, `người họ`) — **không hộp đen**.
- **Công cụ phân tích sau này:** dùng `rea-video`, `claude-video` (`/watch`), và `GPT-code-video-skills/scripts/reverse_video_probe.py` xuất kết quả vào `04_phong_video_ai/output/reference_breakdowns/`.
