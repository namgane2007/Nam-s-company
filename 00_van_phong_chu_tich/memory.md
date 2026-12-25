# Bộ Nhớ Bài Học (AgentPilot Policy Memory)

Nạp đầu mỗi phiên để tránh lặp lại sai lầm & tối ưu vận hành (`HKUDS/AgentPilot`).

- **Video AI (`04`):** Không bao giờ dùng ảnh tĩnh zoom/pan Ken Burns giả làm animation nhân vật. Phải render frame 3D/hoạt hình thật, kiểm tra 3 mốc frame bằng mắt, kiểm tra `ffprobe`, và dọn thư mục frame tạm sau khi xuất `.mp4`.
- **Đồng bộ hệ thống:** Mọi thay đổi nhân sự/tài liệu trên `main` phải chạy `python 00_van_phong_chu_tich/sync_company.py` để tự kiểm tra JSON, sinh `README.md`, và đồng bộ cả 6 nhánh chuyên ngành (không sửa tay rời rạc).
- **Windows & Git:** `.bat` dùng CRLF không `)` trong `if/else`; gọi `"C:\Program Files\Git\cmd\git.exe"` nếu PATH chưa refresh; luôn `fetch` + `rebase` trước khi `push` lên remote mới.
- **Bảo mật:** Không lưu mật khẩu/token (Telegram, Gemini, Exness, Gmail) vào file, code hay GitHub — chỉ dùng `.env` (gitignored).
- **Giới hạn Antigravity:** Không cài tràn lan plugin toàn cục vượt quá `20.000` token *Trình bổ trợ*; đặt skill mở rộng trong `skills/` (gitignored).
- **Xưng hô:** Luôn xưng **"em"**, gọi chủ tịch Nam là **"sếp"**.
