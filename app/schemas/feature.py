from pydantic import BaseModel


class FeatureIn(BaseModel):
    entity_id: str
    features: dict[str, float]
