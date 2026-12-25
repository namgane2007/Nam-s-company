import json
from datetime import datetime
from pathlib import Path
from typing import Any

from .agents import build_team
from .llm import LLMClient


def _load_policy_memory() -> str:
    """Nạp bộ nhớ bài học (Textual Policy Learning kiểu HKUDS/AgentPilot)."""
    mem_path = Path(__file__).resolve().parent / "memory.md"
    if not mem_path.exists():
        return ""
    return mem_path.read_text(encoding="utf-8").strip()


def run_company_sprint(goal: str, output_root: Path | None = None) -> dict[str, Any]:
    """Chạy 1 chu trình làm việc hoàn chỉnh của công ty AI Agent."""
    llm = LLMClient()
    team = build_team(llm)
    policy_memory = _load_policy_memory()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    base_dir = output_root or (Path(__file__).resolve().parent.parent / "output")
    run_dir = base_dir / timestamp
    run_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 68)
    print("  CREATORPILOT AI — CÔNG TY ĐA TÁC TỬ (MULTI-AGENT STARTUP)")
    print("=" * 68)
    print(f"Mục tiêu : {goal}")
    print(f"Chế độ AI: {llm.mode_label}")
    print(f"Bộ nhớ   : {'Đã nạp company/memory.md' if policy_memory else 'Chưa có memory.md'}")
    print(f"Đầu ra   : {run_dir}")
    print("-" * 68)

    transcript: list[dict[str, str]] = []

    def execute_step(step_no: int, agent_key: str, label: str, task: str, context: str = "", role_key: str | None = None) -> str:
        agent = team[agent_key]
        print(
            f"\n[Bước {step_no}/5] [{agent.level}] {agent.name} ({agent.role}) "
            f"[model: {agent.model} · {agent.thinking_level}] — {label}..."
        )
        enriched_context = context
        if policy_memory:
            enriched_context = (
                f"[Bài học từ company/memory.md]\n{policy_memory}\n\n{context}"
                if context
                else f"[Bài học từ company/memory.md]\n{policy_memory}"
            )
        content = agent.perform(task=task, goal=goal, context=enriched_context, role_key=role_key)
        transcript.append(
            {
                "step": str(step_no),
                "level": agent.level,
                "agent": agent.name,
                "role": agent.role,
                "title": agent.title,
                "model": agent.model,
                "thinking_level": agent.thinking_level,
                "label": label,
                "content": content,
            }
        )
        print(f"  -> Hoàn thành ({len(content)} ký tự).")
        return content

    ceo_plan = execute_step(
        1,
        "ceo",
        "Lập kế hoạch & giao việc",
        "Hãy lập kế hoạch tổng thể và giao nhiệm vụ cụ thể cho Researcher, Writer, Developer.",
        role_key="CEO_PLAN",
    )

    research = execute_step(
        2,
        "researcher",
        "Nghiên cứu khách hàng & pain points",
        "Phân tích chân dung người dùng cá nhân/creator, 3 nỗi đau chính và cơ hội khác biệt hóa.",
        context=ceo_plan,
    )

    copywriting = execute_step(
        3,
        "writer",
        "Viết định vị & nội dung SaaS",
        "Viết Hero Copy, nút CTA và đề xuất bảng giá gói SaaS phù hợp người dùng Việt Nam.",
        context=f"{ceo_plan}\n\n{research}",
    )

    architecture = execute_step(
        4,
        "developer",
        "Thiết kế kiến trúc SaaS MVP",
        "Thiết kế stack kỹ thuật gọn nhẹ, danh sách API tối thiểu và lộ trình 2 tuần ra mắt beta.",
        context=f"{ceo_plan}\n\n{research}\n\n{copywriting}",
    )

    ceo_review = execute_step(
        5,
        "ceo",
        "Duyệt kết quả & chốt hành động 7 ngày",
        "Đánh giá ngắn gọn kết quả của cả 3 phòng ban và chốt kế hoạch hành động 7 ngày tới.",
        context=f"{research}\n\n{copywriting}\n\n{architecture}",
        role_key="CEO_REVIEW",
    )

    report_parts = [
        "# Báo cáo Sprint — CreatorPilot AI",
        f"- **Mục tiêu:** {goal}",
        f"- **Thời gian:** {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}",
        f"- **Chế độ AI:** {llm.mode_label}",
        "",
        "---",
        "",
        ceo_plan,
        "",
        "---",
        "",
        research,
        "",
        "---",
        "",
        copywriting,
        "",
        "---",
        "",
        architecture,
        "",
        "---",
        "",
        ceo_review,
        "",
    ]

    report_path = run_dir / "bao_cao_cong_ty.md"
    report_path.write_text("\n".join(report_parts), encoding="utf-8")

    transcript_path = run_dir / "transcript.json"
    transcript_path.write_text(
        json.dumps({"goal": goal, "mode": llm.mode_label, "steps": transcript}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print("\n" + "=" * 68)
    print("  HOÀN TẤT SPRINT CỦA CREATORPILOT AI!")
    print(f"  - Báo cáo tổng hợp : {report_path}")
    print(f"  - Biên bản chi tiết: {transcript_path}")
    print("=" * 68)

    return {
        "goal": goal,
        "mode": llm.mode_label,
        "run_dir": str(run_dir),
        "report_path": str(report_path),
        "transcript_path": str(transcript_path),
    }
