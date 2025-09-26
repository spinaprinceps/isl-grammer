from fastapi import APIRouter, HTTPException
from app.models import SentenceRequest, SentenceResponse
from app import services

router = APIRouter()

@router.get("/ping")
def ping():
    return {"status": "ok"}

@router.post("/translate", response_model=SentenceResponse)
def translate_text(req: SentenceRequest):
    if not req.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    result = services.translate(req.text)
    return {"input": req.text, "output": result}
