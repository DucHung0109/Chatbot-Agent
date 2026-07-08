from offline_graph.offline_state import OfflineState
from llm.client import llm
from langchain_core.messages import HumanMessage
from memory.models import Memory
import yaml


def update_info(state: OfflineState):

    event = state.get("memory_update_event", None)

    if event is None:
        return {}
    memory = yaml.safe_dump(
        {
            "version": event.memory_snapshot.version,
            "facts": event.memory_snapshot.facts,
            "summary": event.memory_snapshot.summary,
            "relationships": event.memory_snapshot.relationships,
        },
        sort_keys=False,
    )

    transcript = "\n".join(
        f"{msg.type}: {msg.content}"
        for msg in event.transcript
    )

    prompt = f"""
You are updating an AI coworker's long-term memory.

Current memory:

{memory}

Conversation:

{transcript}

Update the memory according to the conversation.

Rules:
- Keep unchanged information.
- Update outdated information.
- Add new long-term facts.
- Update the relationship metrics if appropriate.
- Update the summary if necessary.

Return ONLY the updated memory in YAML format.
"""

    structured_llm = llm.with_structured_output(Memory)

   

    for _ in range(3):
        try:
             updated_memory = structured_llm.invoke([HumanMessage(content=prompt)])
        except Exception:
            continue

    return {
        "updated_memory": updated_memory
    }