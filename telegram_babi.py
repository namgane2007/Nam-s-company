import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from company.llm import LLMClient
from company.org_workflow import OrgChartWorkflow
from company.workflow import run_company_sprint

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT_DIR = Path(__file__).resolve().parent
POLL_TIMEOUT = 25


def _load_env() -> None:
    env_path = ROOT_DIR / ".env"
    if not env_path.exists():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = val


def _tg_call(token: str, method: str, payload: dict | None = None) -> dict:
    url = f"https://api.telegram.org/bot{token}/{method}"
    data = json.dumps(payload or {}).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=POLL_TIMEOUT + 15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Telegram API lỗi ({exc.code}): {body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Không kết nối được Telegram API: {exc.reason}") from exc


def _send_message(token: str, chat_id: int, text: str) -> None:
    # Telegram giới hạn 4096 ký tự mỗi tin nhắn.
    chunk_size = 3800
    for i in range(0, len(text), chunk_size):
        _tg_call(
            token,
            "sendMessage",
            {"chat_id": chat_id, "text": text[i : i + chunk_size]},
        )


def _route_department(text: str) -> tuple[str, str]:
    lower = text.lower()
    if any(k in lower for k in ["forex", "exness", "buy", "sell", "xauusd", "eurusd", "ngoại hối", "lệnh", "nến", "rsi", "macd"]):
        return "3. Khối Ngoại Hối & Exness", "Hoàng Nam (forex_lead)"
    if any(k in lower for k in ["video", "youtube", "tiktok", "short", "reel", "kịch bản video", "hook", "rpm"]):
        return "4. Khối Văn Phòng Video AI", "Anh Tuấn (video_lead)"
    if any(k in lower for k in ["nghiên cứu", "tiểu luận", "bài báo", "research", "trích dẫn", "apa", "ieee", "slide", "luận văn"]):
        return "2. Khối Nghiên Cứu Khoa Học", "Thanh Tùng (academic_lead)"
    return "1. Khối SaaS & Kỹ Thuật", "Tuấn Kiệt (developer)"


def _handle_command(token: str, chat_id: int, text: str, allowed_id: str) -> None:
    cmd = text.strip().split()[0].lower()
    if cmd == "/start":
        msg = (
            "Chào anh Nam! Em là Babi — Thư ký riêng của anh.\n"
            f"- Chat ID của anh: {chat_id}\n"
            "- Gõ /org để xem sơ đồ 25 vị trí công ty.\n"
            "- Gõ /status để xem trạng thái hệ thống.\n"
            "- Hoặc nhắn trực tiếp bất kỳ yêu cầu nào, em sẽ truyền đạt xuống CEO Minh Anh và báo cáo lại cho anh!"
        )
        if not allowed_id:
            msg += (
                "\n\n[Lưu ý bảo mật] Hãy copy Chat ID phía trên dán vào dòng "
                "TELEGRAM_ALLOWED_USER_ID= trong file .env rồi chạy lại để chỉ mình anh điều khiển được bot."
            )
        _send_message(token, chat_id, msg)
        return

    if cmd == "/org":
        org = OrgChartWorkflow()
        _send_message(token, chat_id, f"Sơ đồ tổ chức {org.data['company_name']}:\n\n{org.format_tree()}")
        return

    if cmd == "/status":
        llm = LLMClient()
        org = OrgChartWorkflow()
        total = len(org.data["employees"])
        _send_message(
            token,
            chat_id,
            f"Báo cáo nhanh từ Babi:\n"
            f"- Tổng nhân sự: {total} vị trí\n"
            f"- Chế độ AI: {llm.mode_label}\n"
            f"- 4 khối sẵn sàng: SaaS & Kỹ Thuật, Nghiên Cứu Khoa Học, Ngoại Hối & Exness, Văn Phòng Video AI.",
        )
        return

    dept, lead = _route_department(text)
    _send_message(
        token,
        chat_id,
        f"Babi đã nhận chỉ đạo của anh Nam!\n"
        f"-> Chuyển qua CEO Minh Anh → {dept} (Trưởng khối: {lead}).\n"
        f"Đang xử lý và sẽ báo cáo lại ngay...",
    )
    result = run_company_sprint(goal=text)
    report_preview = Path(result["report_path"]).read_text(encoding="utf-8")
    summary = (
        f"[BÁO CÁO TỪ THƯ KÝ BABI]\n"
        f"- Đã xong: Hoàn thành sprint theo chỉ đạo \"{text}\"\n"
        f"- Khối phụ trách: {dept} ({lead})\n"
        f"- Chế độ AI: {result['mode']}\n"
        f"- File báo cáo trên máy: {result['report_path']}\n\n"
        f"--- Trích yếu báo cáo ---\n"
        f"{report_preview[:2500]}"
    )
    _send_message(token, chat_id, summary)


def main() -> None:
    _load_env()
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    allowed_id = os.environ.get("TELEGRAM_ALLOWED_USER_ID", "").strip()

    if not token:
        print("CHƯA CẤU HÌNH TELEGRAM_BOT_TOKEN!")
        print("1. Mở Telegram, tìm @BotFather → gõ /newbot để tạo bot và lấy token.")
        print("2. Đổi tên file .env.example thành .env.")
        print("3. Dán token vào dòng TELEGRAM_BOT_TOKEN=... trong file .env (KHÔNG gửi token lên chat).")
        print("4. Chạy lại: python telegram_babi.py")
        sys.exit(1)

    me = _tg_call(token, "getMe")
    if not me.get("ok"):
        raise RuntimeError(f"Token Telegram không hợp lệ: {me}")
    bot_username = me["result"].get("username", "unknown")
    print("=" * 68)
    print(f"  THƯ KÝ BABI ĐANG TRỰC TELEGRAM (@{bot_username})")
    if allowed_id:
        print(f"  Chế độ bảo mật: CHỈ nhận lệnh từ User ID {allowed_id}")
    else:
        print("  Cảnh báo: Chưa đặt TELEGRAM_ALLOWED_USER_ID (nhắn /start để lấy ID của bạn).")
    print("  Nhấn Ctrl+C để dừng.")
    print("=" * 68)

    offset = 0
    while True:
        try:
            updates = _tg_call(
                token,
                "getUpdates",
                {"offset": offset, "timeout": POLL_TIMEOUT},
            )
            for item in updates.get("result", []):
                offset = item["update_id"] + 1
                message = item.get("message") or {}
                chat = message.get("chat") or {}
                chat_id = chat.get("id")
                sender_id = str((message.get("from") or {}).get("id", ""))
                text = (message.get("text") or "").strip()

                if not chat_id or not text:
                    continue

                if allowed_id and sender_id != allowed_id:
                    _send_message(
                        token,
                        chat_id,
                        "Xin lỗi, tôi là thư ký riêng Babi của anh Nam nên không nhận chỉ đạo từ tài khoản này.",
                    )
                    continue

                _handle_command(token, chat_id, text, allowed_id)
        except KeyboardInterrupt:
            print("\nĐã dừng Thư ký Babi trên Telegram.")
            break
        except Exception as exc:
            print(f"[Lỗi tạm thời] {exc}")
            time.sleep(3)


if __name__ == "__main__":
    main()
