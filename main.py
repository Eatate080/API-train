from fastapi import FastAPI, Depends
from sqlmodel import Session, select
from models import User
from database import create_db_and_tables, get_session

app = FastAPI()

# aiued
TEMPLATES = ["出発","帰宅","就寝"]

class MessageCreate(BaseModel):
    sender_id: str
    template: str


@app.get("/templates")
def get_templates():
    return {"templates": TEMPLATES}

@app.post("/messages")
def create_message(message: MessageCreate):
    if message.template not in TEMPLATES:
        return {"error": "許可されていない定型文です"}

    new_message = {
        "sender_id": message.sender_id,
        "content": message.template,
        "create_at": datetime.now().isoformat()
    }
    messages_db.append(new_message)

    return {"status": "sent", "message": new_message}

@app.get("/messages")
def get_messages():
    return {"messages": messages_db}


