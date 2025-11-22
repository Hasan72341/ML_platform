from pydantic import BaseModel

class PredictionOut(BaseModel):
    entity_id: str
    probability: float
