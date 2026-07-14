import json

from app.agent.llm import llm


def extract_interaction(user_input: str):

    prompt = f"""
You are an AI assistant for a Healthcare CRM.

Extract information from the user's message.

Return ONLY valid JSON.

Use exactly this format:

{{
  "hcp_name": "",
  "interaction_type": "",
  "interaction_date": "",
  "topics_discussed": "",
  "sentiment": ""
}}

Rules:
- hcp_name should be a string.
- interaction_type should be one of: Meeting, Call, Email, Conference.
- interaction_date should be "Today" if today's date is mentioned.
- topics_discussed must be a single string. If there are multiple topics, join them with commas.
- sentiment should be Positive, Neutral, or Negative.
- Do not include any explanation.
- Do not wrap the JSON in markdown.

User Message:
{user_input}
"""

    response = llm.invoke(prompt)

    content = response.content.strip()

    # Remove markdown code fences if present
    if content.startswith("```"):
        content = content.replace("```json", "")
        content = content.replace("```", "")
        content = content.strip()

    # return json.loads(content)
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        print("Invalid AI response:")
        print(content)
        raise




from app.database import SessionLocal
from app.crud import get_interactions_by_hcp


def lookup_hcp(hcp_name: str):

    db = SessionLocal()

    try:
        interactions = get_interactions_by_hcp(db, hcp_name)

        if not interactions:
            return {
                "message": f"No interactions found for {hcp_name}"
            }

        return {
    "hcp_name": hcp_name,
    "total_interactions": len(interactions),
    "interactions": [
        {
            "id": item.id,
            "interaction_type": item.interaction_type,
            "interaction_date": str(item.interaction_date),
            "topics_discussed": item.topics_discussed,
            "sentiment": item.sentiment,
        }
        for item in interactions
    ],
}

    finally:
        db.close()



def followup_recommendation(interaction_summary: str):

    prompt = f"""
You are an experienced pharmaceutical CRM assistant.

Based on the interaction below, suggest 3 practical follow-up actions.

Interaction:

{interaction_summary}

Return the answer as bullet points.
"""

    response = llm.invoke(prompt)

    return response.content



def extract_update_request(user_input: str):

    prompt = f"""
You are an AI assistant for a Healthcare CRM.

Extract the following fields from the user's request.

Return ONLY valid JSON.

Fields:
- interaction_id
- sentiment

User Message:
{user_input}
"""

    response = llm.invoke(prompt)

    content = response.content.strip()

    if content.startswith("```"):
        content = content.replace("```json", "")
        content = content.replace("```", "")
        content = content.strip()

    return json.loads(content)



def summarize_interaction(interaction_text: str):

    prompt = f"""
You are an AI Healthcare CRM assistant.

Summarize the following interaction in 3-5 concise sentences.

Interaction:

{interaction_text}
"""

    response = llm.invoke(prompt)

    return response.content