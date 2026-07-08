from langchain_core.messages import AIMessage

from llm.client import llm

from prompt.persona import build_system_message


def npc_node(state):

    messages = [build_system_message(state["persona"], state["memory"], state.get("hint", ""))]

    messages.extend(state["messages"])

    response = llm.invoke(messages)

    return {
        "messages": [AIMessage(content=response.content)]
    }