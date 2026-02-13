from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from auth import get_tenant_from_key
from rag import get_answer

app = FastAPI(
    title="SaaS RAG API",
    description="API multi-tenant - chaque client accède uniquement à ses propres documents",
    version="1.0.0"
)

# ─── Schéma de la requête ───────────────────────────────────────
class QuestionRequest(BaseModel):
    question: str

    class Config:
        json_schema_extra = {
            "example": {
                "question": "Quelle est la politique de remboursement ?"
            }
        }

# ─── Route principale ───────────────────────────────────────────
@app.post("/ask", summary="Poser une question à votre base documentaire")
async def ask_question(
    body: QuestionRequest,
    x_api_key: str = Header(
        ...,
        alias="X-API-KEY",
        description="Votre clé API (tenantA_key ou tenantB_key)"
    )
):
    # 1. Identifier le client depuis la clé API
    tenant_id = get_tenant_from_key(x_api_key)
    
    if not tenant_id:
        raise HTTPException(
            status_code=401,
            detail="Clé API invalide ou non reconnue."
        )
    
    # 2. Obtenir la réponse depuis les docs du bon client
    result = get_answer(
        question=body.question,
        tenant_id=tenant_id
    )
    
    return {
        "tenant": result["tenant"],
        "question": body.question,
        "answer": result["answer"],
        "sources": result["sources"]
    }

# ─── Route de santé ─────────────────────────────────────────────
@app.get("/health", summary="Vérifier que l'API fonctionne")
async def health():
    return {"status": "ok", "message": "API opérationnelle"}