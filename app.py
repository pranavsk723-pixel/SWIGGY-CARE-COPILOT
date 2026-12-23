"""Part F: FastAPI service (localhost only)."""
from datetime import date
from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator
from src import predict
from src.agent import run_agent
from src.features import categories
from src.memory import Memory
from src.text import classify_ticket

app = FastAPI(title="Swiggy Care Copilot")
SESSIONS: dict[str, Memory] = {}

class Order(BaseModel):
    order_id: str = Field(pattern=r"^ORD\d{6}$")
    customer_id: str = Field(pattern=r"^C\d{4}$")
    order_date: date
    order_hour: int = Field(ge=0, le=23)
    city: str
    city_tier: str
    cuisine_category: str
    membership_level: str = Field(pattern=r"^(Basic|Silver|Gold)$")
    payment_mode: str
    weather: str
    items_count: int = Field(ge=1)
    order_value_inr: float = Field(gt=0)
    delivery_distance_km: float = Field(gt=0)
    promised_eta_min: float = Field(gt=0)
    actual_delivery_min: float = Field(gt=0)
    restaurant_rating: float = Field(ge=0, le=5)
    customer_age: float = Field(ge=0)
    customer_tenure_days: int = Field(ge=0)
    orders_last_90d: int = Field(ge=0)
    avg_order_value_inr: float = Field(gt=0)
    is_high_value_order: bool

    @field_validator("city_tier", "cuisine_category", "payment_mode", "weather")
    @classmethod
    def known(cls, v, info):
        allowed = categories()[info.field_name]
        if v not in allowed:
            raise ValueError(f"must be one of {allowed}")
        return v

class Text(BaseModel):
    text: str = Field(min_length=1, max_length=2000, pattern=r"\S")

class Ask(BaseModel):
    message: str = Field(min_length=1, max_length=2000, pattern=r"\S")
    session_id: str = Field(min_length=1, max_length=100, pattern=r"\S")

@app.get("/health")
def health():
    return {"status": "ok", "model_version": "v2"}

@app.post("/predict-risk")
def predict_risk(order: Order):
    p = predict.predict_one(order.model_dump(mode="json"))
    return {"risk_probability": p, "threshold": predict.RISK_THRESHOLD, "flag": p >= predict.RISK_THRESHOLD}

@app.post("/triage")
def triage(body: Text):
    category, confidence = classify_ticket(body.text)
    return {"category": category, "confidence": confidence}

@app.post("/ask")
def ask(body: Ask):
    return run_agent(body.message, SESSIONS.setdefault(body.session_id, Memory()))