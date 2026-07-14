from sqlalchemy import Column, Integer, String, Date, Time, Text
from app.database import Base


class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    hcp_name = Column(String(100), nullable=False)
    interaction_type = Column(String(50), nullable=False)
    interaction_date = Column(Date)
    interaction_time = Column(Time)
    attendees = Column(String(255))
    topics_discussed = Column(Text)
    materials_shared = Column(String(255))
    samples_distributed = Column(String(255))
    sentiment = Column(String(50))
    outcomes = Column(Text)
    follow_up_actions = Column(Text)