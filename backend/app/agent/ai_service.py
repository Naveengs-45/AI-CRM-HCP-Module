from datetime import datetime

from app.agent.tools import extract_interaction
from app.schemas import InteractionCreate


def create_interaction_from_text(user_text: str):

    data = extract_interaction(user_text)

    print("========== AI OUTPUT ==========")
    print(data)
    print("===============================")

    if data["interaction_date"].lower() == "today":
        data["interaction_date"] = datetime.today().date()

    return InteractionCreate(
        hcp_name=data["hcp_name"],
        interaction_type=data["interaction_type"],
        interaction_date=data["interaction_date"],
        interaction_time=None,
        attendees=None,
        topics_discussed=", ".join(data["topics_discussed"]) if isinstance(data["topics_discussed"], list) else data["topics_discussed"],
        materials_shared=None,
        samples_distributed=None,
        sentiment=data["sentiment"],
        outcomes=None,
        follow_up_actions=None,
    )