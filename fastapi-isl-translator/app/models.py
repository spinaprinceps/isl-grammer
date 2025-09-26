from pydantic import BaseModel

class SentenceRequest(BaseModel):
    text: str

class SentenceResponse(BaseModel):
    input: str
    output: str
