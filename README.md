# CreatorPilot AI — Công ty Multi-Agent bằng Python

Startup SaaS trợ lý AI cho cá nhân và creator, được mô phỏng bằng **4 AI Agent phối hợp** (không cần cài thêm thư viện ngoài — chạy ngay trên Python chuẩn).

## Đội ngũ AI Agent

| Nhân sự | Vai trò | Nhiệm vụ chính |
| :--- | :--- | :--- |
| **Minh Anh** | `CEO` — Founder & Giám đốc Điều hành | Lập kế hoạch, giao việc cho 3 phòng ban, duyệt kết quả & chốt hành động 7 ngày |
| **Gia Huy** | `Researcher` — Trưởng phòng Nghiên cứu | Phân tích khách hàng cá nhân/creator, pain points, cơ hội khác biệt hóa |
| **Bảo Trâm** | `Writer` — Trưởng phòng Nội dung | Viết Hero Copy, nút CTA, định vị & bảng giá SaaS |
| **Tuấn Kiệt** | `Developer` — Kỹ sư Trưởng | Thiết kế kiến trúc SaaS MVP, danh sách API và lộ trình 2 tuần |

## Quy trình làm việc

```text
CEO (Lập kế hoạch)
   └──► Researcher (Nghiên cứu thị trường)
           └──► Writer (Định vị & Nội dung)
                   └──► Developer (Kiến trúc MVP)
                           └──► CEO (Duyệt & Chốt hành động 7 ngày)
```

Mỗi lần chạy sẽ tạo một thư mục trong `output/<ngay_gio>/` gồm:
- `bao_cao_cong_ty.md` — báo cáo tổng hợp đầy đủ từ cả 4 nhân sự.
- `transcript.json` — biên bản trao đổi chi tiết từng bước.

## Cách chạy

### 1. Chạy ngay ở chế độ Demo (không cần API key)
```powershell
cd C:\Project\creatorpilot-ai
python main.py
```

Hoặc truyền mục tiêu riêng của bạn:
```powershell
python main.py "Xây trợ lý AI tóm tắt podcast thành bài viết LinkedIn cho creator"
```

Hoặc nhập tương tác:
```powershell
python main.py --ask
```

### 2. Chuyển sang dùng AI thật (Gemini API)
1. Đổi tên `.env.example` thành `.env`.
2. Điền `GEMINI_API_KEY=...` (lấy tại Google AI Studio).
3. Chạy lại `python main.py` — hệ thống sẽ tự chuyển sang chế độ **LIVE**!

## Workflow riêng: Sắp xếp cấp độ nhân viên

Dùng file riêng `org_manager.py` (dữ liệu lưu tại `company/org_data.json`):

```powershell
# Mở menu tương tác (khuyên dùng)
python org_manager.py

# Xem bảng & cây tổ chức hiện tại
python org_manager.py --show

# Thăng cấp / đổi cấp độ nhanh
python org_manager.py --promote writer
python org_manager.py --set-level researcher L4

# Đổi người quản lý trực tiếp
python org_manager.py --set-manager writer developer

# Xuất sơ đồ ra output/org_chart.md
python org_manager.py --export
```

## Cấu trúc thư mục

```text
creatorpilot-ai/
├── main.py                # Chạy sprint đa tác tử
├── org_manager.py         # Workflow riêng sắp xếp cấp độ nhân viên
├── README.md              # Tài liệu hướng dẫn
├── .env.example           # Mẫu cấu hình Gemini API (tùy chọn)
├── .gitignore
├── company/
│   ├── __init__.py
│   ├── llm.py             # Kết nối Gemini REST API hoặc chế độ Demo
│   ├── agent.py           # Lớp Agent cơ bản
│   ├── agents.py          # Khai báo 4 nhân sự CreatorPilot AI
│   ├── workflow.py        # Luồng phối hợp & xuất báo cáo
│   ├── org_data.json      # Dữ liệu cấp độ & sơ đồ nhân viên
│   └── org_workflow.py    # Logic sắp xếp cấp bậc & xuất cây tổ chức
└── output/                # Kết quả mỗi lần chạy (tự tạo)
```
