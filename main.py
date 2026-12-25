import sys

from company.workflow import run_company_sprint

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

DEFAULT_GOAL = "Ra mắt trợ lý AI viết kịch bản & lên lịch nội dung đúng giọng điệu cho creator Việt Nam"


def main() -> None:
    args = sys.argv[1:]
    if args and args[0] == "--ask":
        goal = input("Nhập mục tiêu/ý tưởng cho công ty AI Agent: ").strip() or DEFAULT_GOAL
    elif args:
        goal = " ".join(args).strip()
    else:
        goal = DEFAULT_GOAL

    run_company_sprint(goal)


if __name__ == "__main__":
    main()
