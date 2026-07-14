from app.agent.tools import extract_update_request
from app.crud import get_interaction_by_id, update_interaction
from app.schemas import InteractionCreate


def update_interaction_from_text(db, user_text: str):

    data = extract_update_request(user_text)

    interaction = get_interaction_by_id(
        db,
        data["interaction_id"]
    )

    if not interaction:
        return {"message": "Interaction not found"}

    updated = InteractionCreate(
        hcp_name=interaction.hcp_name,
        interaction_type=interaction.interaction_type,
        interaction_date=interaction.interaction_date,
        interaction_time=interaction.interaction_time,
        attendees=interaction.attendees,
        topics_discussed=interaction.topics_discussed,
        materials_shared=interaction.materials_shared,
        samples_distributed=interaction.samples_distributed,
        sentiment=data["sentiment"],
        outcomes=interaction.outcomes,
        follow_up_actions=interaction.follow_up_actions,
    )

    return update_interaction(
        db,
        interaction.id,
        updated
    )