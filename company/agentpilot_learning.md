# Áp Dụng `HKUDS/AgentPilot` Vào Công ty AI Agent của Nam

- **Nguồn:** https://github.com/HKUDS/AgentPilot
- **Bản tải cục bộ:** `skills/AgentPilot/`

## 3 cơ chế cốt lõi được đưa vào công ty

### 1. Textual Policy Learning (`company/memory.md`)
- Giữ nguyên trọng số AI nhưng giúp **đội ngũ càng làm càng khôn lên** nhờ ghi lại bài học từ sai lầm và phản hồi thật.
- Trước mỗi sprint, `company/workflow.py` tự động nạp `company/memory.md` vào ngữ cảnh làm việc của Agent.

### 2. MemorySummarizer (chắt lọc bài học, không làm phình token)
- Sau mỗi sprint quan trọng, **Thư ký Babi (`L5 · neon`)** cùng **CEO Minh Anh (`L5 · carbon`)** chỉ giữ lại các quy tắc ngắn gọn, tái sử dụng được — **không copy nguyên log dài** vào `memory.md`.

### 3. Strategy Layer & Token Budget Control (tư duy UCB)
- **Tận dụng cái đã hiệu quả (Exploit):** Dùng lại quy trình/skill đã chạy tốt (`ponytail`, `superpowers`, `GPT-code-video-skills`...).
- **Thử nghiệm có kiểm soát (Explore):** Khi cần cải tiến hướng mới (video trend mới, phương pháp nghiên cứu mới, chiến lược Forex demo mới), thử quy mô nhỏ trước và **dừng sớm** nếu không hiệu quả để bảo toàn token & vốn.
