# AI-First CRM HCP Module

## Overview

This project is an AI-powered Healthcare CRM module developed as part of the technical assignment.

Users can log Healthcare Professional (HCP) interactions either manually through a structured form or by using an AI Assistant powered by LangGraph and Groq LLM.

---

## Tech Stack

### Frontend
- React
- Vite
- Axios

### Backend
- FastAPI
- SQLAlchemy
- PostgreSQL

### AI
- LangGraph
- Groq LLM (Gemma2-9B)

---

## Features

- Log HCP Interaction
- AI Assistant
- AI Entity Extraction
- View Previous Interactions
- Delete Interaction
- REST APIs
- PostgreSQL Database

---

## LangGraph Tools

1. Log Interaction
2. Edit Interaction
3. HCP Lookup
4. Follow-up Recommendation
5. Summarization

---

## Project Structure

```
backend/
frontend/
README.md
```

---

## Backend Setup

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

---

## Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

---

## API Endpoints

POST /log-interaction

GET /interactions

GET /interaction/{id}

PUT /interaction/{id}

DELETE /interaction/{id}

POST /agent

---

## Author

Naveen G S