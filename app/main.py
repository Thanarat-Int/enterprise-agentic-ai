from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .simple_llm import SimpleLLM
from .rag import search_kb
from .tools import get_branch_status, create_incident

app = FastAPI(title="Agentic Enterprise AI - PoC")

# static
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def serve_ui():
    return FileResponse("static/index.html")


# ===== API =====

llm = SimpleLLM()

class ChatRequest(BaseModel):
    question: str


@app.post("/chat")
def chat(req: ChatRequest):
    q = req.question.lower()

    # --- Agentic routing ---
    if "branch" in q and ("down" in q or "offline" in q):
        status = get_branch_status("BKK-001")
        if not status["online"]:
            ticket = create_incident("BKK-001", "SEV1")
            return {
                "response": llm.answer(
                    question=req.question,
                    tool_result=str(status) + "\n" + str(ticket)
                )
            }

    # --- fallback to RAG ---
    results = search_kb(req.question)
    if results:
        return {
            "response": llm.answer(
                question=req.question,
                evidence=results[0]["content"],
                citations=[results[0]["source"]]
            )
        }

    return {"response": llm.answer(question=req.question)}
