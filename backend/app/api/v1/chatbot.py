from fastapi import APIRouter, Depends
from pydantic import BaseModel
from app.services.chatbot.rule_based import get_bot_response
from app.api.deps import get_current_active_user

router = APIRouter(prefix="/chatbot", tags=["chatbot"])

class MessageIn(BaseModel):
    message: str

class MessageOut(BaseModel):
    response: str

@router.post("/", response_model=MessageOut)
async def chat(message_in: MessageIn, current_user = Depends(get_current_active_user)):
    response = get_bot_response(message_in.message)
    return {"response": response}
