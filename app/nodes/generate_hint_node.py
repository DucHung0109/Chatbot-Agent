from langchain_core.messages import HumanMessage

from offline_graph.offline_state import OfflineState
from llm.client import llm
from utils.hintBus import hint_bus

def generate_hint(state: OfflineState):

    event = state["memory_update_event"]

    conversation = "\n".join(
        f"{msg.type}: {msg.content}"
        for msg in event.transcript
    )

    prompt = f"""
You are an expert conversation coach.

If the following conversation appears to be getting stuck else return the empty string.

Generate a short internal hint that will help the AI continue the conversation naturally.

Rules:
- Maximum 3 bullet points.
- Do NOT answer the user.
- Do NOT repeat previous responses.
- Focus on changing the conversation strategy.
- Return plain text only.

Conversation:

{conversation}
"""

    hint = llm.invoke(
        [HumanMessage(content=prompt)]
    ).content.strip()

    hint_bus.publish(hint)

    return {}