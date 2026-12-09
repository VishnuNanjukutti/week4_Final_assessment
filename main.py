from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from rag_assistant import ask_manual
from classifier import classify_ticket
from chat_assistant import chat_assistant

app = FastAPI(
    title="Mini Support Assistant",
    version="1.0.0"
)


class AskRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)


class Source(BaseModel):
    page: int


class AskResponse(BaseModel):
    answer: str
    sources: list[Source]


class ClassifyRequest(BaseModel):
    ticket: str = Field(min_length=1, max_length=2000)


class ClassifyResponse(BaseModel):
    category: str


class ChatResponse(BaseModel):
    answer: str
    mode: str
    sources: list[Source]
    tools_used: list[dict]


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest):
    try:
        return ask_manual(request.question)

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Unable to generate an answer. Please try again."
        )


@app.post("/classify", response_model=ClassifyResponse)
def classify(request: ClassifyRequest):
    try:
        return classify_ticket(request.ticket)

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Unable to classify the ticket. Please try again."
        )


@app.post("/chat", response_model=ChatResponse)
def chat(request: AskRequest):
    try:
        return chat_assistant(request.question)

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Unable to process the chat request. Please try again."
        )