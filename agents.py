from langchain_groq import ChatGroq

from config import CONFIG
from prompts import AGENT_PROMPTS


class TradingAgent:
    def __init__(self, agent_id: int):
        self.id = agent_id
        self.llm = ChatGroq(
            api_key=CONFIG["GROQ_API_KEY"],
            model=CONFIG["GROQ_MODEL"],
            temperature=0.3,
        )
        self.system_prompt = AGENT_PROMPTS.get(f"agent{agent_id}", "")

    def run(self, task: str, context: str = "") -> str:
        prompt = f"{self.system_prompt}\n\nContexte: {context}\n\nTâche: {task}"
        response = self.llm.invoke(prompt)
        return response.content


agents = {i: TradingAgent(i) for i in range(1, 8)}