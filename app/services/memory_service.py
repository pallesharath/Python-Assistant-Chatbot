from app.database.db import SessionLocal
from app.models.chat_model import ChatHistory

def save_message(user_id: str, role: str, message: str):
    db = SessionLocal()
    chat = ChatHistory(user_id=user_id, role=role, message=message)
    db.add(chat)
    db.commit()
    db.close()

def get_chat_history(user_id: str):
    db = SessionLocal()
    chats = db.query(ChatHistory).filter(
        ChatHistory.user_id == user_id
    ).all()
    db.close()

    return [
        {"role": chat.role, "content": chat.message}
        for chat in chats
    ]