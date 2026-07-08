from langchain_core.messages import HumanMessage, AIMessage
from memory.models import Memory, MemoryUpdateEvent
from graph.npc_graph import graph
from prompt.persona import load_persona
from utils.eventBus import event_bus

class NPCAgent:

    def __init__(self, persona_path, session_id,):

        self.persona = load_persona(persona_path)

        self.session_id = session_id

    def chat(self, text):

        result = graph.invoke(

            {
                "session_id": self.session_id,
                "persona": self.persona,

                "messages": [HumanMessage(content=text)]

            },

            config={
                "configurable": {
                    "thread_id":self.session_id
                    }
                }

        )

        memory = result["memory"]
        event_bus.publish(MemoryUpdateEvent(
            session_id=self.session_id,
            memory_snapshot=memory,
            transcript=result["messages"],
            supervisor_decision=result.get("supervisor_decision", None)
        ))

        return result["messages"][-1].content