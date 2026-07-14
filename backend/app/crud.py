from sqlalchemy.orm import Session
from app.models import Interaction
from app.schemas import InteractionCreate
from app.models import Interaction


def create_interaction(db: Session, interaction: InteractionCreate):

    new_interaction = Interaction(
        hcp_name=interaction.hcp_name,
        interaction_type=interaction.interaction_type,
        interaction_date=interaction.interaction_date,
        interaction_time=interaction.interaction_time,
        attendees=interaction.attendees,
        topics_discussed=interaction.topics_discussed,
        materials_shared=interaction.materials_shared,
        samples_distributed=interaction.samples_distributed,
        sentiment=interaction.sentiment,
        outcomes=interaction.outcomes,
        follow_up_actions=interaction.follow_up_actions,
    )

    db.add(new_interaction)
    db.commit()
    db.refresh(new_interaction)

    return new_interaction



def update_interaction(db: Session, interaction_id: int, interaction: InteractionCreate):
    db_interaction = db.query(Interaction).filter(
        Interaction.id == interaction_id
    ).first()

    if not db_interaction:
        return None

    db_interaction.hcp_name = interaction.hcp_name
    db_interaction.interaction_type = interaction.interaction_type
    db_interaction.interaction_date = interaction.interaction_date
    db_interaction.interaction_time = interaction.interaction_time
    db_interaction.attendees = interaction.attendees
    db_interaction.topics_discussed = interaction.topics_discussed
    db_interaction.materials_shared = interaction.materials_shared
    db_interaction.samples_distributed = interaction.samples_distributed
    db_interaction.sentiment = interaction.sentiment
    db_interaction.outcomes = interaction.outcomes
    db_interaction.follow_up_actions = interaction.follow_up_actions

    db.commit()
    db.refresh(db_interaction)

    return db_interaction




def delete_interaction(db: Session, interaction_id: int):
    db_interaction = (
        db.query(Interaction)
        .filter(Interaction.id == interaction_id)
        .first()
    )

    if not db_interaction:
        return None

    db.delete(db_interaction)
    db.commit()

    return {"message": "Interaction deleted successfully"}







def get_all_interactions(db: Session):
    return db.query(Interaction).all()

def get_interaction_by_id(db: Session, interaction_id: int):
    return db.query(Interaction).filter(
        Interaction.id == interaction_id
    ).first()


def get_interactions_by_hcp(db: Session, hcp_name: str):
    return (
        db.query(Interaction)
        .filter(Interaction.hcp_name == hcp_name)
        .all()
    )