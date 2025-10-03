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

from fastapi import APIRouter
from app.services.rag.rag_service import RAGService
from pydantic import BaseModel

router = APIRouter()
rag = RAGService()

class RAGQuery(BaseModel):
    query: str

@router.post("/rag")
def rag_query(data: RAGQuery):
    answer = rag.answer(data.query)
    return {"query": data.query, "answer": answer}
