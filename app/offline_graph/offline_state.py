from langgraph.graph import MessagesState
from typing import Any, List, Dict
from memory.models import Memory, MemoryUpdateEvent

class OfflineState(MessagesState):
    memory_update_event: MemoryUpdateEvent
    updated_memory: Memory