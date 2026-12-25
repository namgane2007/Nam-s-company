# Bộ Nhớ Bài Học (Policy Memory) — Công ty AI Agent của Nam

Lấy cảm hứng từ cơ chế **Textual Policy Learning (`memory.md`)** của [`HKUDS/AgentPilot`](https://github.com/HKUDS/AgentPilot).
Mỗi khi bắt đầu sprint mới, **tất cả AI Agent** tự động đọc file này để **không lặp lại sai lầm cũ** và **tiết kiệm token**.

---

## 1. Bài học thực tế đã rút ra (Windows, Git, Môi trường)

1. **File `.bat` trên Windows phải lưu kiểu xuống dòng `CRLF` (`\r\n`)**, mã hóa ASCII/UTF-8 không BOM — lưu kiểu LF (`\n`) của macOS/Linux có thể khiến `cmd.exe` lỗi và tự tắt ngay.
2. **Tránh dấu ngoặc đơn `)` bên trong khối `if/else (...)` của `cmd.exe`**: dùng `goto` đơn giản thay vì lồng ngoặc trong `echo`, và **luôn chạy thử mock cả nhánh thành công lẫn nhánh lỗi** trước khi bàn giao cho sếp.
3. **Khi vừa cài xong công cụ mới (như Git)**, cửa sổ Explorer/Terminal cũ có thể chưa nhận `PATH` mới → gọi đường dẫn đầy đủ (`"C:\Program Files\Git\cmd\git.exe"`) hoặc nhắc sếp mở lại cửa sổ.
4. **Trước khi `git push` lên repo GitHub mới tạo**, luôn `git fetch origin` để kiểm tra xem remote đã có sẵn `README.md` chưa; nếu có thì `git rebase origin/main` sạch sẽ trước khi push.
5. **Lỗi `npm` bị chặn trong PowerShell** trên Windows mặc định do `ExecutionPolicy: Restricted` → sửa một lần bằng `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`.
6. **Không bao giờ lưu token/mật khẩu (Telegram, Gemini, Exness) vào code hay chat** — luôn dùng file `.env` và đưa `.env` vào `.gitignore`.

## 2. Bài học về Thiết kế AI Agent & Tối ưu Token

1. **Áp dụng mô hình Strategy vs Execution (`AgentPilot`):** không dùng model đắt nhất cho mọi việc.
   - `L5` **Babi** (`neon · high`) — hiểu ý sếp, truyền đạt ngắn gọn & tổng hợp báo cáo.
   - `L5` **CEO Minh Anh** (`carbon · high`) — chiến lược sâu & duyệt liên khối.
   - `L4` **4 Trưởng khối** (`neon · high`) — thiết kế quy trình & kiểm soát đầu ra.
   - `L3` **Senior** (`helium · medium/high`) — thực thi chính, tốc độ cao, tiết kiệm output token.
   - `L2/L1` **Middle/Junior** (`hydrogen · low/medium`) — format, kiểm tra trích dẫn, tác vụ lặp lại.
2. **Áp dụng `ponytail`:** ưu tiên thư viện chuẩn Python (zero-dependency) trước khi cài gói ngoài (đặc biệt trên Python 3.15 mới).
3. **Dừng đúng lúc khi đã đủ tốt (Token Budget):** tránh viết dài dòng, tránh lặp lại nội dung cũ; mỗi sprint kết thúc luôn chắt lọc 1–3 bài học mới vào file này (`MemorySummarizer` style).
4. **Xưng hô bắt buộc:** Luôn xưng **"em"**, gọi chủ tịch Nam là **"sếp"**.

## 3. Nhật ký cập nhật bài học mới (sau mỗi sprint)

- **2026-12-25:** Khởi tạo bộ nhớ bài học từ phiên thiết lập môi trường Git/Python/Node/npm, đẩy `test-setup` lên GitHub, xây bộ máy 25 vị trí, tích hợp 6 bộ skill GitHub và học cơ chế `HKUDS/AgentPilot`.
