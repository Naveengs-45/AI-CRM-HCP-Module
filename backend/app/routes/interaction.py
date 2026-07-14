from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import InteractionCreate
from app.agent.ai_service import create_interaction_from_text

from app.crud import (
    create_interaction,
    get_all_interactions,
    get_interaction_by_id,
    update_interaction,
    delete_interaction,
)

router = APIRouter()

from pydantic import BaseModel
class AIRequest(BaseModel):
    message: str



@router.post("/log-interaction")
def log_interaction(
    interaction: InteractionCreate,
    db: Session = Depends(get_db)
):
    return create_interaction(db, interaction)


@router.get("/interactions")
def get_interactions(
    db: Session = Depends(get_db)
):
    return get_all_interactions(db)


@router.get("/interaction/{interaction_id}")
def get_interaction(
    interaction_id: int,
    db: Session = Depends(get_db)
):
    return get_interaction_by_id(db, interaction_id)


@router.put("/interaction/{interaction_id}")
def edit_interaction(
    interaction_id: int,
    interaction: InteractionCreate,
    db: Session = Depends(get_db)
):
    return update_interaction(db, interaction_id, interaction)



@router.delete("/interaction/{interaction_id}")
def remove_interaction(
    interaction_id: int,
    db: Session = Depends(get_db)
):
    return delete_interaction(db, interaction_id)



@router.post("/agent")
def ai_agent(request: AIRequest, db: Session = Depends(get_db)):

    interaction = create_interaction_from_text(request.message)

    return create_interaction(db, interaction)