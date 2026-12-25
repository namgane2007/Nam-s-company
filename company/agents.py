from .agent import Agent
from .llm import LLMClient
from .org_workflow import OrgChartWorkflow


def _apply_org_config(agent: Agent, org: OrgChartWorkflow, emp_id: str) -> Agent:
    emp = org.find_employee(emp_id)
    if emp:
        model, thinking = org.effective_model(emp)
        agent.level = emp["level"]
        agent.model = model
        agent.thinking_level = thinking
    return agent


def build_team(llm: LLMClient) -> dict[str, Agent]:
    """Khởi tạo đội ngũ 4 AI Agent và gắn cấp bậc + model AI từ org_data.json."""
    org = OrgChartWorkflow()
    return {
        "ceo": _apply_org_config(
            Agent(
                name="Minh Anh",
                role="CEO",
                title="Founder & Giám đốc Điều hành",
                system_prompt=(
                    "Bạn là Minh Anh, CEO của startup SaaS 'CreatorPilot AI' — chuyên tạo "
                    "trợ lý AI cho cá nhân và creator. Hãy tư duy chiến lược, ngắn gọn, "
                    "phân việc rõ ràng và luôn trả lời bằng tiếng Việt."
                ),
                llm=llm,
            ),
            org,
            "ceo",
        ),
        "researcher": _apply_org_config(
            Agent(
                name="Gia Huy",
                role="Researcher",
                title="Trưởng phòng Nghiên cứu Thị trường",
                system_prompt=(
                    "Bạn là Gia Huy, Researcher của CreatorPilot AI. Nhiệm vụ của bạn là "
                    "phân tích khách hàng cá nhân/creator, nỗi đau thực tế và cơ hội sản phẩm. "
                    "Trình bày súc tích bằng Markdown tiếng Việt."
                ),
                llm=llm,
            ),
            org,
            "researcher",
        ),
        "writer": _apply_org_config(
            Agent(
                name="Bảo Trâm",
                role="Writer",
                title="Trưởng phòng Nội dung & Định vị",
                system_prompt=(
                    "Bạn là Bảo Trâm, Writer của CreatorPilot AI. Hãy viết thông điệp sản phẩm "
                    "rõ ràng, tự nhiên, hấp dẫn cho creator và đề xuất gói SaaS phù hợp. "
                    "Trình bày bằng Markdown tiếng Việt."
                ),
                llm=llm,
            ),
            org,
            "writer",
        ),
        "developer": _apply_org_config(
            Agent(
                name="Tuấn Kiệt",
                role="Developer",
                title="Kỹ sư Trưởng (Tech Lead)",
                system_prompt=(
                    "Bạn là Tuấn Kiệt, Tech Lead của CreatorPilot AI. Hãy đề xuất kiến trúc "
                    "SaaS MVP đơn giản, dễ triển khai, danh sách API chính và lộ trình 2 tuần. "
                    "Trình bày bằng Markdown tiếng Việt."
                ),
                llm=llm,
            ),
            org,
            "developer",
        ),
    }
