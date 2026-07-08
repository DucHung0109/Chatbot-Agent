from dotenv import load_dotenv
from agents.npc import NPCAgent
from pathlib import Path
from utils.eventBus import event_bus
import threading
from workers import OfflineWorker
import warnings
from pydantic.json_schema import PydanticJsonSchemaWarning

warnings.filterwarnings(
    "ignore",
    category=PydanticJsonSchemaWarning,
)

BASE_DIR = Path(__file__).resolve().parent
yaml_path = BASE_DIR / "config" / "personas" / "pm.yaml"
load_dotenv()

worker = OfflineWorker()

threading.Thread(
    target=worker.start,
    daemon=True
).start()

agent = NPCAgent(yaml_path, "2")

print("=" * 50)
print(" AI Coworker Engine ")
print("=" * 50)

while True:

    message = input("\nYou > ")

    if message.lower() in [

        "exit",

        "quit",

    ]:

        break

    response = agent.chat(message)

    print(f"\nAssistant > {response}")