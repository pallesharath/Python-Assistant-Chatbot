from fastapi import APIRouter
from app.services.llm_service import generate_response
from app.schemas.chat_schema import ChatRequest

router = APIRouter()


@router.post("/chat")
def chat(request: ChatRequest):
    try:
        message = request.message

        # For now, don't use DB — send single user message to LLM
        messages = [{"role": "user", "content": message}]

        response = generate_response(messages)

        return {"response": response}

    except Exception as e:
        print("Chat Route Error:", e)
        return {"response": "⚠️ Error processing your request."}