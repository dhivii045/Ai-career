from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..db import models, session
from ..core import security
from ..core.local_ai import adviser_ai
from pydantic import BaseModel
from typing import List, Optional
import datetime

router = APIRouter()

class MessageRequest(BaseModel):
    content: str
    conversation_id: Optional[int] = None

class Message(BaseModel):
    role: str
    content: str
    created_at: datetime.datetime

    class Config:
        from_attributes = True

@router.post("/message", response_model=Message)
def send_message(
    request: MessageRequest, 
    db: Session = Depends(session.get_db),
    current_user: models.User = Depends(security.get_current_user)
):
    # 1. Provide a default conversation if none exists
    conversation = None
    if request.conversation_id:
        conversation = db.query(models.Conversation).filter(
            models.Conversation.id == request.conversation_id,
            models.Conversation.user_id == current_user.id
        ).first()
    
    if not conversation:
        conversation = models.Conversation(user_id=current_user.id)
        db.add(conversation)
        db.commit()
        db.refresh(conversation)

    # 2. Save User Message
    user_msg = models.Message(
        conversation_id=conversation.id,
        role="user",
        content=request.content
    )
    db.add(user_msg)
    db.commit()

    # 3. Get History for Context
    history_msgs = db.query(models.Message).filter(
        models.Message.conversation_id == conversation.id
    ).order_by(models.Message.created_at).limit(10).all()
    
    history = [{"role": m.role, "content": m.content} for m in history_msgs]

    # 4. Generate AI Response
    try:
        ai_response_content = adviser_ai.generate_response(request.content, history)
    except Exception as e:
        print(f"AI Error: {e}")
        ai_response_content = "I'm having trouble thinking right now. Please try again."

    # 5. Save AI Message
    ai_msg = models.Message(
        conversation_id=conversation.id,
        role="model",
        content=ai_response_content
    )
    db.add(ai_msg)
    db.commit()
    db.refresh(ai_msg)

    return ai_msg

@router.get("/history", response_model=List[Message])
def get_history(
    db: Session = Depends(session.get_db),
    current_user: models.User = Depends(security.get_current_user)
):
    # Get the most recent conversation
    conversation = db.query(models.Conversation).filter(
        models.Conversation.user_id == current_user.id
    ).order_by(models.Conversation.created_at.desc()).first()
    
    if not conversation:
        return []
        
    messages = db.query(models.Message).filter(
        models.Message.conversation_id == conversation.id
    ).order_by(models.Message.created_at).all()
    
    return messages
