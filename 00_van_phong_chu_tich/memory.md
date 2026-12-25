# Bộ Nhớ Bài Học (AgentPilot Policy Memory)

Nạp đầu mỗi phiên để tránh lặp lại sai lầm & tiết kiệm token (`HKUDS/AgentPilot`).

- **Windows `.bat`:** Luôn dùng CRLF, tránh ngoặc `)` trong `if/else (...)`, test mock trước khi giao.
- **Git:** Gọi `"C:\Program Files\Git\cmd\git.exe"` nếu PATH chưa refresh; luôn `fetch` + `rebase` trước khi `push` nếu remote đã có `README.md`.
- **Bảo mật:** Không lưu token/mật khẩu (Telegram, Gemini, Exness) vào code hay chat — luôn dùng `.env` (gitignored).
- **Tối ưu token:** Phân tầng model (`Carbon`→`Neon`→`Helium`→`Hydrogen`); `ponytail` (ưu tiên stdlib/code gọn); dừng đúng lúc khi đủ tốt.
- **Xưng hô:** Luôn xưng **"em"**, gọi **"sếp"**.
