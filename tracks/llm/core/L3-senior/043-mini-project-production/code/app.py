import hmac

import anthropic
from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

from assistant import Assistant
from budget import BudgetExceeded


class Question(BaseModel):
    question: str = Field(min_length=1, max_length=500)


def create_app(assistant: Assistant, api_keys: dict) -> FastAPI:
    """api_keys: {khóa: user}. Nơi gọi đọc khóa từ biến môi trường hoặc kho bí mật."""
    app = FastAPI(title="Trợ lý đơn hàng")

    def current_user(x_api_key: str = Header(default="")) -> str:
        for key, user in api_keys.items():
            if hmac.compare_digest(key.encode(), x_api_key.encode()):
                return user
        raise HTTPException(401, "invalid_api_key")

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.post("/chat")
    def chat(body: Question, user: str = Depends(current_user)):
        try:
            return assistant.answer(user, body.question)
        except BudgetExceeded:
            raise HTTPException(429, "budget_exceeded") from None
        except anthropic.APIError:
            raise HTTPException(503, "model_unavailable") from None

    @app.post("/confirm/{action_id}")
    def confirm(action_id: str, user: str = Depends(current_user)):
        if not assistant.shop.confirm(user, action_id):
            raise HTTPException(404, "action_not_found")
        return {"status": "cancelled"}

    @app.get("/metrics")
    def metrics(user: str = Depends(current_user)):
        if user != "operator":
            raise HTTPException(403, "forbidden")
        records = assistant.records
        outcomes = {}
        for record in records:
            outcomes[record["outcome"]] = outcomes.get(record["outcome"], 0) + 1
        return {"requests": len(records), "outcomes": outcomes,
                "cost_usd": round(sum(r["cost_usd"] for r in records), 6)}

    return app
