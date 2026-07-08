from abc import ABC, abstractmethod
from memory.models import Memory

class MemoryRepository(ABC):

    @abstractmethod
    def load(self, session_id: str) -> Memory:
        ...

    @abstractmethod
    def save(self, session_id: str, memory: Memory):
        ...

    @abstractmethod
    def current_version(self, session_id: str) -> int:
        ...