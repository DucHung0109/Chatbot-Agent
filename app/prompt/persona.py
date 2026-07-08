import yaml
from langchain_core.messages import SystemMessage


def load_persona(path: str):

    with open(path, "r", encoding="utf8") as f:
        return yaml.safe_load(f)


def build_system_message(persona, memory, hint=""):

    prompt = f"""
        You are {persona["name"]}.

        Role:
        {persona["role"]}

        Personality:
        {", ".join(persona["personality"])}

        Goals:
        {chr(10).join(persona["goals"])}

        Constraints:
        {chr(10).join(persona["constraints"])}

        Communication:
        {persona["communication_style"]}

        Hint: {hint}

        You have access to the following memory:
        Facts: {memory.facts}
        Relationship: {memory.relationships}    
        Summary: {memory.summary}

        Stay in character.
    """

    return SystemMessage(content=prompt)