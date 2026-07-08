from langchain_core.messages import HumanMessage

from agents.supervisor import SupervisorDecision
from llm.client import llm
import os
from dotenv import load_dotenv
load_dotenv()

UPDATE_INTERVAL = int(os.getenv("UPDATE_INTERVAL", 5))


def _rule_engine(state):

    human_turns = sum(
        isinstance(m, HumanMessage)
        for m in state["messages"]
    )

    decision = SupervisorDecision()

    decision.need_summary = (
        human_turns > 0
        and human_turns % UPDATE_INTERVAL == 0
    )

    decision.need_fact_extract = (
        human_turns > 0
        and human_turns % UPDATE_INTERVAL == 0
    )

    return decision


def _llm_supervisor(state):

    conversation = []

    for msg in state["messages"][-10:]:

        role = msg.__class__.__name__

        conversation.append(

            f"{role}: {msg.content}"

        )

    prompt = f"""
            You are the invisible supervisor of a business simulation.

            Your task is to monitor the conversation.

            Current Summary:
            {state.get("summary","")}

            Current Facts:
            {state.get("facts",{})}

            Relationship:
            {state.get("relationship",{})}

            Conversation:
            {chr(10).join(conversation)}

            Determine ONLY these fields:

            need_retrieval
            need_tool
            tool
            need_hint
            conversation_stage
            reason

            Return JSON only.
        """

    structured_llm = llm.with_structured_output(
        SupervisorDecision
    )

    decision = structured_llm.invoke(prompt)

    return decision


def supervisor_node(state):

    rule = _rule_engine(state)
    # llm = _llm_supervisor(state)

    llm = SupervisorDecision(
        need_retrieval=False,
        need_tool=False,
        tool=None,
        need_hint=False,
        conversation_stage="normal",
        reason="No special action needed."
    )

    decision = SupervisorDecision(

        need_summary=rule.need_summary,

        need_fact_extract=rule.need_fact_extract,

        need_retrieval=llm.need_retrieval,

        need_tool=llm.need_tool,

        tool=llm.tool,

        need_hint=llm.need_hint,

        conversation_stage=llm.conversation_stage,

        reason=llm.reason,

    )

    return {
        "supervisor_decision": decision.model_dump()
    }