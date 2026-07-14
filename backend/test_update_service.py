from app.database import SessionLocal
from app.agent.update_service import update_interaction_from_text

db = SessionLocal()

result = update_interaction_from_text(
    db,
    "Update interaction 8. Change the sentiment to Neutral."
)

print(result)