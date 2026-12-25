import json
import os
import urllib.error
import urllib.request
from pathlib import Path


def _load_dotenv_if_present() -> None:
    """Đọc file .env ở thư mục gốc dự án (không cần cài thêm thư viện)."""
    env_path = Path(__file__).resolve().parent.parent / ".env"
    if not env_path.exists():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


_load_dotenv_if_present()


class LLMClient:
    """Bộ kết nối AI: dùng Gemini API nếu có GEMINI_API_KEY, ngược lại chạy Demo."""

    def __init__(self) -> None:
        self.api_key = os.environ.get("GEMINI_API_KEY", "").strip()
        self.model = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash").strip() or "gemini-2.5-flash"

    @property
    def is_live(self) -> bool:
        return bool(self.api_key)

    @property
    def mode_label(self) -> str:
        return f"LIVE (Gemini: {self.model})" if self.is_live else "DEMO (không cần API key)"

    def generate(
        self,
        role: str,
        system_prompt: str,
        user_prompt: str,
        goal: str,
        model: str | None = None,
        thinking_level: str | None = None,
    ) -> str:
        chosen_model = (model or "").strip() or self.model
        if self.is_live:
            return self._call_gemini(system_prompt, user_prompt, chosen_model, thinking_level)
        return self._mock_response(role, goal, user_prompt)

    def _call_gemini(
        self,
        system_prompt: str,
        user_prompt: str,
        model: str,
        thinking_level: str | None = None,
    ) -> str:
        url = (
            f"https://generativelanguage.googleapis.com/v1beta/models/"
            f"{model}:generateContent?key={self.api_key}"
        )
        gen_config: dict = {"temperature": 0.7}
        if thinking_level:
            gen_config["thinkingConfig"] = {"thinkingLevel": thinking_level}
        payload = {
            "system_instruction": {"parts": [{"text": system_prompt}]},
            "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
            "generationConfig": gen_config,
        }
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                result = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"Lỗi gọi Gemini API ({exc.code}): {body}") from exc
        except urllib.error.URLError as exc:
            raise RuntimeError(f"Không kết nối được Gemini API: {exc.reason}") from exc

        candidates = result.get("candidates", [])
        if not candidates:
            raise RuntimeError("Gemini API không trả về kết quả nào.")
        parts = candidates[0].get("content", {}).get("parts", [])
        return "".join(part.get("text", "") for part in parts).strip()

    def _mock_response(self, role: str, goal: str, user_prompt: str) -> str:
        if role == "CEO_PLAN":
            return (
                f"## Kế hoạch điều hành cho mục tiêu: {goal}\n\n"
                "Chào cả đội **CreatorPilot AI**! Hôm nay chúng ta sẽ triển khai sprint nhanh "
                "để biến mục tiêu trên thành bản thiết kế SaaS sẵn sàng làm MVP.\n\n"
                "### Phân công công việc:\n"
                "1. **Gia Huy (Researcher):** Phân tích chân dung người dùng cá nhân/creator, "
                "3 nỗi đau lớn nhất, và khoảng trống thị trường.\n"
                "2. **Bảo Trâm (Writer):** Dựa trên nghiên cứu, viết thông điệp định vị (UVP), "
                "tên gói sản phẩm, và nội dung trang giới thiệu (Landing Copy).\n"
                "3. **Tuấn Kiệt (Developer):** Thiết kế kiến trúc SaaS MVP đơn giản, API chính, "
                "và đề xuất lộ trình code trong 2 tuần."
            )
        if role == "Researcher":
            return (
                f"## Báo cáo Nghiên cứu Thị trường — {goal}\n\n"
                "### 1. Chân dung khách hàng mục tiêu\n"
                "- **Nhóm chính:** Solopreneur, YouTuber, TikToker, Newsletter writer (18–35 tuổi).\n"
                "- **Hành vi:** Tự làm mọi thứ (lên ý tưởng, viết kịch bản, đăng bài, trả lời fan) "
                "nên luôn thiếu thời gian.\n\n"
                "### 2. 3 nỗi đau lớn nhất (Pain Points)\n"
                "1. **Bí ý tưởng & phân mảnh công cụ:** Phải nhảy qua lại giữa Notion, ChatGPT, "
                "Docs và lịch đăng bài.\n"
                "2. **Nội dung không đúng giọng điệu cá nhân:** AI thông thường viết nghe máy móc, "
                "phải sửa tay quá nhiều.\n"
                "3. **Không đo được hiệu quả:** Không biết chủ đề nào nên nhân rộng.\n\n"
                "### 3. Cơ hội khác biệt hóa cho CreatorPilot AI\n"
                "- Tích hợp **Voice Profile** (học phong cách viết của riêng từng creator).\n"
                "- Một quy trình khép kín: **Ý tưởng → Kịch bản → Lịch đăng → Gợi ý tối ưu**."
            )
        if role == "Writer":
            return (
                f"## Định vị & Nội dung Sản phẩm — {goal}\n\n"
                "### Thông điệp chính (Hero Copy)\n"
                "- **Tiêu đề:** *Trợ lý AI hiểu giọng điệu của bạn — biến 1 ý tưởng thành cả tuần nội dung.*\n"
                "- **Phụ đề:** CreatorPilot AI giúp cá nhân và creator lên ý tưởng, viết đúng phong cách, "
                "và giữ nhịp đăng bài đều đặn chỉ trong 15 phút mỗi ngày.\n"
                "- **Nút CTA:** `Dùng thử miễn phí 7 ngày`\n\n"
                "### Cấu trúc gói SaaS đề xuất\n"
                "| Gói | Giá/tháng | Điểm nổi bật |\n"
                "| :--- | :--- | :--- |\n"
                "| **Free** | 0₫ | 1 Voice Profile, 15 ý tưởng/tháng |\n"
                "| **Creator** | 199.000₫ | Không giới hạn ý tưởng, viết kịch bản & lịch đăng |\n"
                "| **Pro Studio** | 499.000₫ | Multi-channel, phân tích hiệu suất, cộng tác nhóm |"
            )
        if role == "Developer":
            return (
                f"## Thiết kế Kiến trúc SaaS MVP — {goal}\n\n"
                "### 1. Stack kỹ thuật gọn nhẹ (ra mắt nhanh)\n"
                "- **Frontend:** Next.js + Tailwind CSS (giao diện web SaaS sạch, responsive).\n"
                "- **Backend:** FastAPI (Python) hoặc Next.js API Routes.\n"
                "- **Database:** PostgreSQL / Supabase (quản lý user, Voice Profile, content calendar).\n"
                "- **AI Engine:** Gemini API (tạo ý tưởng, kịch bản theo Voice Profile).\n\n"
                "### 2. Các API Endpoint tối thiểu cho bản MVP\n"
                "- `POST /api/voice-profile` — Lưu mẫu bài viết để AI học giọng văn.\n"
                "- `POST /api/ideas/generate` — Sinh 10 ý tưởng nội dung theo chủ đề tuần.\n"
                "- `POST /api/scripts/draft` — Biến 1 ý tưởng thành kịch bản hoàn chỉnh.\n"
                "- `GET /api/calendar` — Lấy lịch đăng bài của creator.\n\n"
                "### 3. Lộ trình xây dựng 2 tuần\n"
                "- **Tuần 1:** Auth, Voice Profile, sinh ý tưởng & viết nháp.\n"
                "- **Tuần 2:** Lịch đăng bài, trang giá, deploy bản beta cho 20 creator dùng thử."
            )
        return (
            f"## Tổng kết & Phê duyệt từ CEO — {goal}\n\n"
            "Cả đội đã hoàn thành bản thiết kế nền tảng đồng bộ và bám sát nhu cầu của creator cá nhân.\n\n"
            "### Đánh giá nhanh\n"
            "- **Nghiên cứu:** Xác định rõ 3 nỗi đau thật và lợi thế cạnh tranh (`Voice Profile`).\n"
            "- **Nội dung:** Thông điệp ngắn gọn, dễ hiểu, có bảng giá rõ ràng cho thị trường Việt Nam.\n"
            "- **Kỹ thuật:** Phạm vi MVP rất gọn, hoàn toàn có thể ra bản beta trong 2 tuần.\n\n"
            "### Kế hoạch hành động 7 ngày tới\n"
            "1. Ngày 1–2: Khảo sát nhanh 10 creator thực tế để kiểm chứng nỗi đau.\n"
            "2. Ngày 3–4: Dựng landing page thu email đăng ký sớm (waitlist).\n"
            "3. Ngày 5–7: Code tính năng đầu tiên (`Voice Profile` + sinh ý tưởng bằng Gemini API)."
        )
