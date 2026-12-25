from dataclasses import dataclass, field
from typing import List

from .llm import LLMClient


@dataclass
class Agent:
    """Đại diện cho một nhân sự AI trong công ty CreatorPilot AI."""

    name: str
    role: str
    title: str
    system_prompt: str
    llm: LLMClient
    level: str = "L3"
    model: str = "gemini-helium"
    thinking_level: str = "medium"
    history: List[dict] = field(default_factory=list)

    def perform(self, task: str, goal: str, context: str = "", role_key: str | None = None) -> str:
        """Nhận nhiệm vụ + ngữ cảnh từ đồng nghiệp, xử lý bằng model riêng và lưu vào bộ nhớ."""
        user_prompt = f"Mục tiêu chung của công ty: {goal}\n\n"
        if context:
            user_prompt += f"Thông tin từ các phòng ban trước:\n{context}\n\n"
        user_prompt += f"Nhiệm vụ của bạn:\n{task}"

        result = self.llm.generate(
            role=role_key or self.role,
            system_prompt=self.system_prompt,
            user_prompt=user_prompt,
            goal=goal,
            model=self.model,
            thinking_level=self.thinking_level,
        )
        self.history.append(
            {
                "task": task,
                "model": self.model,
                "thinking_level": self.thinking_level,
                "result": result,
            }
        )
        return result
