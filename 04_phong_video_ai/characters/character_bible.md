# Character Bible — Dàn Nhân Vật Video AI (`04_phong_video_ai`)

Tất cả nhân vật phải **khác biệt rõ về ngoại hình, màu chủ đạo, ngữ điệu và vai trò** (tạo thêm nhân vật mới khi có series mới, không trùng màu/phụ kiện).

## 4 nhân vật gốc (đã lưu cùng thư mục)

| Mã | File ảnh | Đặc điểm nhận diện | Tính cách & Vai trò | Ngữ điệu giọng nói | Cử động / Animation mặc định |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`C01`** | `char_01_green_hoodie.jpg` | Hoodie xanh lá + tai nghe xanh lá | Trầm tĩnh, tinh tế, hay "chốt câu đắt" (phản biện nhẹ) | Giọng nam trầm vừa, chậm rãi, tự nhiên, hơi chill | Nhún nhẹ theo nhịp, gật đầu, nháy mắt, tay đút túi rồi chỉ nhẹ khi chốt ý |
| **`C02`** | `char_02_blonde_scarf.jpg` | Tóc vàng + khăn quàng tím bay | Năng động, tò mò, dẫn chuyện chính (Host) | Giọng sáng, nhanh vừa, thân thiện, lên giọng ở câu hỏi | Chạy/nhảy vào khung hình, khăn tím tung bay theo gió, vẫy tay mở hook |
| **`C03`** | `char_03_red_cap.jpg` | Mũ lưỡi trai đội ngược đỏ + băng tay đỏ + sneaker đỏ | Hài hước, nhiệt huyết, phản ứng mạnh (Viral Hook / Reaction) | Giọng cao, giàu năng lượng, nhấn mạnh từ khóa bất ngờ | Bật nhảy, giơ ngón cái, zoom-in biểu cảm khi bất ngờ, lắc đầu/vỗ tay |
| **`C04`** | `char_04_blue_tie.jpg` | Kính tròn + cà vạt xanh dương | Học thuật, logic, giải thích sâu (Analyst / Explainer) | Giọng rõ ràng, chắc chắn, ngắt nhịp chuẩn sư phạm | Đẩy kính, chỉ vào biểu đồ/bảng trắng, xoay tay giải thích từng bước |

## Chuẩn bắt buộc cho MỌI video AI

1. **Cử động & hoạt ảnh:** Không dùng ảnh tĩnh đứng yên — tối thiểu có idle breathing, chớp mắt, lip-sync/nhép miệng, chuyển tư thế theo câu thoại, chuyển cảnh mượt (`Remotion` / code animation).
2. **Bối cảnh (Background):** Hợp chủ đề video (phòng studio, bảng trắng phân tích, sàn chứng khoán/crypto, phòng học, đường phố tối giản) — luôn có độ sâu nhẹ để nhân vật nổi bật.
3. **Ngữ điệu (Voiceover):** Đúng cảm xúc từng nhân vật, ngắt nghỉ tự nhiên, không đọc đều đều kiểu robot.
4. **Phụ đề (Captions):** Đồng bộ từng cụm từ (word-level/phrase highlight), chữ to rõ dễ đọc trên điện thoại, đặt trong vùng an toàn của TikTok / YouTube Shorts / Facebook Reels.
5. **Bổ sung nhân vật mới:** Khi cần vai mới (vd: nữ doanh nhân, cảnh sát kiểm chứng, khách hàng), đặt mã `C05+`, khác biệt rõ về màu sắc, kiểu tóc/phụ kiện và giọng nói.
