from langgraph.graph import MessagesState
from typing import Any
from memory.models import Memory
from utils.hintBus import hint_bus

class NPCState(MessagesState):
    session_id: str
    persona: dict
    memory: Memory
    context: dict[str, Any]
    hint: str = ""
    supervisor_decision: dict[str, Any]