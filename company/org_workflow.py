import json
from pathlib import Path
from typing import Any

DEFAULT_DATA_PATH = Path(__file__).resolve().parent / "org_data.json"
DEFAULT_EXPORT_PATH = Path(__file__).resolve().parent.parent / "output" / "org_chart.md"
VALID_THINKING_LEVELS = ("minimal", "low", "medium", "high", "xhigh")


class OrgChartWorkflow:
    """Workflow riêng để quản lý cấp độ nhân viên & phân tầng model AI trong CreatorPilot AI."""

    def __init__(self, data_path: Path | None = None) -> None:
        self.data_path = data_path or DEFAULT_DATA_PATH
        self.data = self._load()

    def _load(self) -> dict[str, Any]:
        if not self.data_path.exists():
            raise FileNotFoundError(f"Không tìm thấy file dữ liệu cấp bậc: {self.data_path}")
        return json.loads(self.data_path.read_text(encoding="utf-8"))

    def save(self) -> None:
        self.data_path.write_text(
            json.dumps(self.data, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    def _level_map(self) -> dict[str, dict[str, Any]]:
        return {lvl["code"].upper(): lvl for lvl in self.data["levels"]}

    def _level_rank(self, code: str) -> int:
        level = self._level_map().get(code.upper())
        return int(level["rank"]) if level else 0

    def effective_model(self, emp: dict[str, Any]) -> tuple[str, str]:
        """Lấy model & thinking_level thực tế (ưu tiên cấu hình riêng, sau đó mặc định theo cấp)."""
        lvl = self._level_map().get(emp["level"].upper(), {})
        model = emp.get("model") or lvl.get("default_model", "gemini-helium")
        thinking = emp.get("thinking_level") or lvl.get("default_thinking", "medium")
        return model, thinking

    def find_employee(self, emp_id: str) -> dict[str, Any] | None:
        target = emp_id.strip().lower()
        for emp in self.data["employees"]:
            if emp["id"].lower() == target or emp["name"].lower() == target:
                return emp
        return None

    def sorted_employees(self) -> list[dict[str, Any]]:
        """Trả về danh sách nhân viên sắp xếp từ cấp cao nhất xuống thấp nhất."""
        return sorted(
            self.data["employees"],
            key=lambda e: (-self._level_rank(e["level"]), e["department"], e["name"]),
        )

    def _would_create_cycle(self, emp_id: str, new_manager_id: str | None) -> bool:
        current = new_manager_id
        visited = set()
        while current:
            if current.lower() == emp_id.lower():
                return True
            if current.lower() in visited:
                return True
            visited.add(current.lower())
            mgr = self.find_employee(current)
            current = mgr["reports_to"] if mgr else None
        return False

    def set_level(self, emp_id: str, new_level: str, sync_model: bool = True) -> dict[str, Any]:
        """Cập nhật cấp độ (L1..L5) cho nhân viên; tùy chọn cập nhật model theo tầng."""
        emp = self.find_employee(emp_id)
        if not emp:
            raise ValueError(f"Không tìm thấy nhân viên: {emp_id}")
        code = new_level.strip().upper()
        level_info = self._level_map().get(code)
        if not level_info:
            valid = ", ".join(sorted(self._level_map().keys(), reverse=True))
            raise ValueError(f"Cấp độ không hợp lệ: {new_level}. Chọn một trong: {valid}")
        old_level = emp["level"]
        emp["level"] = code
        if sync_model:
            emp["model"] = level_info.get("default_model", "gemini-helium")
            emp["thinking_level"] = level_info.get("default_thinking", "medium")
        self.save()
        return {"employee": emp, "old_level": old_level, "new_level": code}

    def set_model(self, emp_id: str, model: str, thinking_level: str | None = None) -> dict[str, Any]:
        """Gán riêng model AI và mức thinking cho một chức vụ/nhân viên."""
        emp = self.find_employee(emp_id)
        if not emp:
            raise ValueError(f"Không tìm thấy nhân viên: {emp_id}")
        clean_model = model.strip()
        if not clean_model:
            raise ValueError("Tên model không được để trống.")
        emp["model"] = clean_model
        if thinking_level:
            clean_think = thinking_level.strip().lower()
            if clean_think not in VALID_THINKING_LEVELS:
                raise ValueError(
                    f"Thinking level không hợp lệ: {thinking_level}. "
                    f"Chọn một trong: {', '.join(VALID_THINKING_LEVELS)}"
                )
            emp["thinking_level"] = clean_think
        self.save()
        return emp

    def change_level_by(self, emp_id: str, delta: int) -> dict[str, Any]:
        """Thăng cấp (+1) hoặc hạ cấp (-1) cho nhân viên."""
        emp = self.find_employee(emp_id)
        if not emp:
            raise ValueError(f"Không tìm thấy nhân viên: {emp_id}")
        levels_sorted = sorted(self.data["levels"], key=lambda x: x["rank"])
        ranks = [lvl["code"].upper() for lvl in levels_sorted]
        idx = ranks.index(emp["level"].upper())
        new_idx = max(0, min(len(ranks) - 1, idx + delta))
        return self.set_level(emp["id"], ranks[new_idx])

    def set_manager(self, emp_id: str, manager_id: str | None) -> dict[str, Any]:
        """Đổi người quản lý trực tiếp (bỏ trống hoặc None = đứng đầu)."""
        emp = self.find_employee(emp_id)
        if not emp:
            raise ValueError(f"Không tìm thấy nhân viên: {emp_id}")
        normalized_mgr: str | None = None
        if manager_id and manager_id.strip().lower() not in {"none", "null", ""}:
            mgr = self.find_employee(manager_id)
            if not mgr:
                raise ValueError(f"Không tìm thấy người quản lý: {manager_id}")
            if self._would_create_cycle(emp["id"], mgr["id"]):
                raise ValueError("Không thể gán quản lý này vì sẽ tạo vòng lặp báo cáo!")
            normalized_mgr = mgr["id"]
        emp["reports_to"] = normalized_mgr
        self.save()
        return emp

    def add_employee(
        self,
        emp_id: str,
        name: str,
        role: str,
        department: str,
        level: str = "L2",
        reports_to: str | None = "ceo",
        model: str | None = None,
        thinking_level: str | None = None,
    ) -> dict[str, Any]:
        """Thêm nhân viên AI mới vào sơ đồ cấp bậc (tự gắn model mặc định theo cấp)."""
        clean_id = emp_id.strip().lower().replace(" ", "_")
        if not clean_id:
            raise ValueError("ID nhân viên không được để trống.")
        if self.find_employee(clean_id):
            raise ValueError(f"Đã tồn tại nhân viên có ID: {clean_id}")
        code = level.strip().upper()
        level_info = self._level_map().get(code)
        if not level_info:
            valid = ", ".join(sorted(self._level_map().keys(), reverse=True))
            raise ValueError(f"Cấp độ không hợp lệ: {level}. Chọn một trong: {valid}")
        mgr_id: str | None = None
        if reports_to and reports_to.strip().lower() not in {"none", "null", ""}:
            mgr = self.find_employee(reports_to)
            if not mgr:
                raise ValueError(f"Không tìm thấy người quản lý: {reports_to}")
            mgr_id = mgr["id"]

        chosen_model = (model or "").strip() or level_info.get("default_model", "gemini-helium")
        chosen_think = (thinking_level or "").strip().lower() or level_info.get("default_thinking", "medium")
        if chosen_think not in VALID_THINKING_LEVELS:
            raise ValueError(
                f"Thinking level không hợp lệ: {chosen_think}. "
                f"Chọn một trong: {', '.join(VALID_THINKING_LEVELS)}"
            )

        new_emp = {
            "id": clean_id,
            "name": name.strip(),
            "role": role.strip(),
            "department": department.strip(),
            "level": code,
            "reports_to": mgr_id,
            "model": chosen_model,
            "thinking_level": chosen_think,
        }
        self.data["employees"].append(new_emp)
        self.save()
        return new_emp

    def remove_employee(self, emp_id: str) -> dict[str, Any]:
        """Xóa nhân viên và tự động chuyển cấp dưới lên người quản lý của người đó."""
        emp = self.find_employee(emp_id)
        if not emp:
            raise ValueError(f"Không tìm thấy nhân viên: {emp_id}")
        fallback_mgr = emp["reports_to"]
        for other in self.data["employees"]:
            if other["reports_to"] == emp["id"]:
                other["reports_to"] = fallback_mgr
        self.data["employees"] = [e for e in self.data["employees"] if e["id"] != emp["id"]]
        self.save()
        return emp

    def format_tree(self) -> str:
        """Hiển thị sơ đồ tổ chức dạng cây kèm model AI."""
        by_manager: dict[str | None, list[dict[str, Any]]] = {}
        for emp in self.sorted_employees():
            by_manager.setdefault(emp["reports_to"], []).append(emp)

        lines: list[str] = []

        def walk(manager_id: str | None, prefix: str = "") -> None:
            children = by_manager.get(manager_id, [])
            for idx, child in enumerate(children):
                is_last = idx == len(children) - 1
                branch = "└── " if is_last else "├── "
                model, thinking = self.effective_model(child)
                lines.append(
                    f"{prefix}{branch}[{child['level']}] {child['name']} — "
                    f"{child['role']} ({model} · {thinking}, id: {child['id']})"
                )
                next_prefix = prefix + ("    " if is_last else "│   ")
                walk(child["id"], next_prefix)

        walk(None)
        return "\n".join(lines) if lines else "(Chưa có nhân viên nào)"

    def format_table(self) -> str:
        """Hiển thị bảng nhân viên sắp xếp từ cấp cao xuống thấp kèm model AI."""
        lines = [
            f"{'Cấp':<4} {'ID':<12} {'Họ tên':<13} {'Vai trò':<12} {'Model AI':<20} {'Thinking':<9} {'Sếp'}",
            "-" * 86,
        ]
        for emp in self.sorted_employees():
            mgr = emp["reports_to"] or "—"
            model, thinking = self.effective_model(emp)
            lines.append(
                f"{emp['level']:<4} {emp['id']:<12} {emp['name']:<13} "
                f"{emp['role']:<12} {model:<20} {thinking:<9} {mgr}"
            )
        return "\n".join(lines)

    def export_markdown(self, export_path: Path | None = None) -> Path:
        """Xuất sơ đồ cấp bậc & phân tầng model AI ra file Markdown."""
        out_path = export_path or DEFAULT_EXPORT_PATH
        out_path.parent.mkdir(parents=True, exist_ok=True)
        level_lines = [
            f"| **{lvl['code']}** | {lvl['title']} | `{lvl.get('default_model', '—')}` (`{lvl.get('default_thinking', '—')}`) | {lvl['description']} |"
            for lvl in sorted(self.data["levels"], key=lambda x: -x["rank"])
        ]
        emp_lines = []
        for e in self.sorted_employees():
            model, thinking = self.effective_model(e)
            skills_text = ", ".join(e.get("skills", [])) or "—"
            emp_lines.append(
                f"| **{e['level']}** | `{e['id']}` | {e['name']} | {e['role']} | `{model}` | `{thinking}` | {skills_text} | `{e['reports_to'] or '—'}` |"
            )
        content = "\n".join(
            [
                f"# Sơ đồ cấp độ nhân viên & phân tầng Model AI — {self.data['company_name']}",
                "",
                "## 1. Hệ thống cấp bậc & Model mặc định",
                "",
                "| Cấp | Tên cấp bậc | Model mặc định (Thinking) | Mô tả quyền hạn |",
                "| :--- | :--- | :--- | :--- |",
                *level_lines,
                "",
                "## 2. Danh sách nhân sự (cao → thấp)",
                "",
                "| Cấp | ID | Họ tên | Vai trò | Model AI | Thinking | Kỹ năng (Excel/Word/PPT/Canva) | Báo cáo cho |",
                "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
                *emp_lines,
                "",
                "## 3. Cây tổ chức",
                "",
                "```text",
                self.format_tree(),
                "```",
                "",
            ]
        )
        out_path.write_text(content, encoding="utf-8")
        return out_path
