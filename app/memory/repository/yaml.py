from memory.models import Memory
from memory.repository.base import MemoryRepository
import yaml
import os

class YamlMemoryRepository(MemoryRepository):
    def __init__(self, file_path: str):
        self.file_path = file_path

    def load(self, session_id: str) -> Memory:
        try:
            with open(self.file_path, 'r') as f:
                data = yaml.safe_load(f)
                if data and session_id in data:
                    return Memory.from_dict(data[session_id])
        except FileNotFoundError:
            pass
        return Memory()

    def save(self, session_id: str, memory: Memory):
        try:
            with open(self.file_path + f"/{session_id}/memory.yaml", 'r') as f:
                data = yaml.safe_load(f) or {}
        except FileNotFoundError:
            data = {}

        data = memory

        os.makedirs(self.file_path + f"/{session_id}", exist_ok=True)
                    
        with open(self.file_path + f"/{session_id}/memory.yaml", 'w') as f:
            yaml.safe_dump(data, f)

    def current_version(self, session_id: str) -> int:
        memory = self.load(session_id)
        return memory.version