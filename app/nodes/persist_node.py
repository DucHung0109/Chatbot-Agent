from offline_graph.offline_state import OfflineState
from memory.repository.yaml import YamlMemoryRepository
import os
from dotenv import load_dotenv
load_dotenv()

repository = YamlMemoryRepository(os.getenv("memory"))


def persist_memory(state: OfflineState):

    event = state["memory_update_event"]
    memory = state["updated_memory"]


    if memory is None:
        return {}

    repository.save(
        session_id=event.session_id,
        memory=memory,
    )

    return {}