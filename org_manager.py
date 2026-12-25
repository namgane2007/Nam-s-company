import argparse
import sys

from company.org_workflow import OrgChartWorkflow

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def print_overview(wf: OrgChartWorkflow) -> None:
    print("\n" + "=" * 86)
    print(f"  SƠ ĐỒ CẤP ĐỘ NHÂN VIÊN & MODEL AI — {wf.data['company_name']}")
    print("=" * 86)
    print("\n[Bảng xếp hạng từ cao → thấp]")
    print(wf.format_table())
    print("\n[Cây tổ chức]")
    print(wf.format_tree())
    print("=" * 86)


def interactive_menu(wf: OrgChartWorkflow) -> None:
    while True:
        print_overview(wf)
        print(
            "\nChọn thao tác:\n"
            "  1. Đặt cấp độ nhân viên (L1–L5, tự đồng bộ model mặc định)\n"
            "  2. Thăng cấp (+1 bậc)\n"
            "  3. Hạ cấp (-1 bậc)\n"
            "  4. Gán riêng Model AI & mức Thinking cho nhân viên\n"
            "  5. Đổi người quản lý trực tiếp\n"
            "  6. Thêm nhân viên mới\n"
            "  7. Xóa nhân viên\n"
            "  8. Xuất sơ đồ ra file Markdown (output/org_chart.md)\n"
            "  0. Thoát"
        )
        choice = input("\nNhập lựa chọn (0-8): ").strip()
        try:
            if choice == "0":
                print("Đã lưu và thoát workflow sắp xếp cấp độ nhân viên.")
                break
            elif choice == "1":
                emp_id = input("Nhập ID hoặc tên nhân viên: ")
                lvl = input("Nhập cấp độ mới (L1, L2, L3, L4, L5): ")
                res = wf.set_level(emp_id, lvl)
                print(
                    f"-> Đã đổi {res['employee']['name']}: {res['old_level']} → {res['new_level']} "
                    f"(model: {res['employee']['model']} · {res['employee']['thinking_level']})"
                )
            elif choice == "2":
                emp_id = input("Nhập ID hoặc tên nhân viên cần thăng cấp: ")
                res = wf.change_level_by(emp_id, +1)
                print(
                    f"-> Đã thăng cấp {res['employee']['name']}: {res['old_level']} → {res['new_level']} "
                    f"(model: {res['employee']['model']} · {res['employee']['thinking_level']})"
                )
            elif choice == "3":
                emp_id = input("Nhập ID hoặc tên nhân viên cần hạ cấp: ")
                res = wf.change_level_by(emp_id, -1)
                print(
                    f"-> Đã hạ cấp {res['employee']['name']}: {res['old_level']} → {res['new_level']} "
                    f"(model: {res['employee']['model']} · {res['employee']['thinking_level']})"
                )
            elif choice == "4":
                emp_id = input("Nhập ID hoặc tên nhân viên: ")
                model = input("Tên model (vd: gemini-4-carbon, gemini-4-neon, gemini-helium, gemini-4-hydrogen): ")
                thinking = input("Mức thinking (minimal, low, medium, high, xhigh): ")
                emp = wf.set_model(emp_id, model, thinking)
                print(f"-> {emp['name']} hiện dùng: {emp['model']} · {emp['thinking_level']}")
            elif choice == "5":
                emp_id = input("Nhập ID hoặc tên nhân viên: ")
                mgr_id = input("Nhập ID người quản lý mới (gõ 'none' nếu đứng đầu): ")
                emp = wf.set_manager(emp_id, mgr_id)
                print(f"-> {emp['name']} hiện báo cáo cho: {emp['reports_to'] or '—'}")
            elif choice == "6":
                emp_id = input("ID nhân viên mới (vd: marketer): ")
                name = input("Họ tên: ")
                role = input("Vai trò (vd: Marketing): ")
                dept = input("Phòng ban: ")
                lvl = input("Cấp độ (L1-L5, mặc định L2): ").strip() or "L2"
                mgr = input("Báo cáo cho ID nào (mặc định ceo): ").strip() or "ceo"
                model = input("Model riêng (Enter để dùng mặc định theo cấp): ").strip() or None
                thinking = input("Thinking riêng (Enter để dùng mặc định theo cấp): ").strip() or None
                emp = wf.add_employee(emp_id, name, role, dept, lvl, mgr, model, thinking)
                print(f"-> Đã thêm [{emp['level']}] {emp['name']} ({emp['model']} · {emp['thinking_level']})")
            elif choice == "7":
                emp_id = input("Nhập ID hoặc tên nhân viên cần xóa: ")
                emp = wf.remove_employee(emp_id)
                print(f"-> Đã xóa {emp['name']} ({emp['id']})")
            elif choice == "8":
                out_path = wf.export_markdown()
                print(f"-> Đã xuất sơ đồ ra: {out_path}")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập từ 0 đến 8.")
        except ValueError as exc:
            print(f"[Lỗi] {exc}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Workflow sắp xếp cấp độ nhân viên & model AI")
    parser.add_argument("--show", action="store_true", help="Hiển thị bảng & cây tổ chức hiện tại")
    parser.add_argument("--export", action="store_true", help="Xuất sơ đồ ra output/org_chart.md")
    parser.add_argument("--set-level", nargs=2, metavar=("EMP_ID", "LEVEL"), help="Đặt cấp độ nhân viên (L1-L5)")
    parser.add_argument("--set-model", nargs=3, metavar=("EMP_ID", "MODEL", "THINKING"), help="Gán riêng model & thinking level")
    parser.add_argument("--promote", metavar="EMP_ID", help="Thăng cấp nhân viên lên 1 bậc")
    parser.add_argument("--demote", metavar="EMP_ID", help="Hạ cấp nhân viên xuống 1 bậc")
    parser.add_argument("--set-manager", nargs=2, metavar=("EMP_ID", "MANAGER_ID"), help="Đổi người quản lý trực tiếp")
    parser.add_argument("--add", nargs=6, metavar=("ID", "NAME", "ROLE", "DEPT", "LEVEL", "MANAGER_ID"), help="Thêm nhân viên mới")
    parser.add_argument("--remove", metavar="EMP_ID", help="Xóa nhân viên")
    args = parser.parse_args()

    wf = OrgChartWorkflow()

    has_cli_action = any(
        [
            args.show,
            args.export,
            args.set_level,
            args.set_model,
            args.promote,
            args.demote,
            args.set_manager,
            args.add,
            args.remove,
        ]
    )
    if not has_cli_action:
        interactive_menu(wf)
        return

    if args.set_level:
        res = wf.set_level(args.set_level[0], args.set_level[1])
        print(
            f"Đã đổi {res['employee']['name']}: {res['old_level']} → {res['new_level']} "
            f"(model: {res['employee']['model']} · {res['employee']['thinking_level']})"
        )
    if args.set_model:
        emp = wf.set_model(args.set_model[0], args.set_model[1], args.set_model[2])
        print(f"{emp['name']} hiện dùng: {emp['model']} · {emp['thinking_level']}")
    if args.promote:
        res = wf.change_level_by(args.promote, +1)
        print(
            f"Đã thăng cấp {res['employee']['name']}: {res['old_level']} → {res['new_level']} "
            f"(model: {res['employee']['model']} · {res['employee']['thinking_level']})"
        )
    if args.demote:
        res = wf.change_level_by(args.demote, -1)
        print(
            f"Đã hạ cấp {res['employee']['name']}: {res['old_level']} → {res['new_level']} "
            f"(model: {res['employee']['model']} · {res['employee']['thinking_level']})"
        )
    if args.set_manager:
        emp = wf.set_manager(args.set_manager[0], args.set_manager[1])
        print(f"{emp['name']} hiện báo cáo cho: {emp['reports_to'] or '—'}")
    if args.add:
        emp = wf.add_employee(*args.add)
        print(f"Đã thêm [{emp['level']}] {emp['name']} ({emp['model']} · {emp['thinking_level']})")
    if args.remove:
        emp = wf.remove_employee(args.remove)
        print(f"Đã xóa {emp['name']} ({emp['id']})")
    if args.show:
        print_overview(wf)
    if args.export:
        out_path = wf.export_markdown()
        print(f"Đã xuất sơ đồ ra: {out_path}")


if __name__ == "__main__":
    main()
