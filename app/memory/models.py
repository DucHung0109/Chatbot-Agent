from dataclasses import dataclass, field

@dataclass
class Memory:
    version: int = 0
    facts: dict = field(default_factory=dict)
    summary: list[str] = field(default_factory=list)
    relationships: dict = field(default_factory=dict)

@dataclass
class MemoryUpdateEvent:
    session_id: str
    memory_snapshot: Memory
    transcript: list[dict]
    supervisor_decision: dict = field(default_factory=dict)