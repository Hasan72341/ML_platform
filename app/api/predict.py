from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.db.models import Feature, Prediction
from app.schemas.prediction import PredictionOut
from app.services.inference import predict
from app.deps import get_current_user

router = APIRouter(prefix="/predict", tags=["predict"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/{entity_id}", response_model=PredictionOut)
def run_prediction(
    entity_id: str,
    user: str = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    rows = db.query(Feature).filter(Feature.entity_id == entity_id).all()
    if not rows:
        raise HTTPException(404, "No features found")

    feature_map = {r.feature_name: r.feature_value for r in rows}
    prob = predict(feature_map)

    db.add(
        Prediction(
            entity_id=entity_id,
            prediction=prob,
            model_version="torch_norm_v1"
        )
    )
    db.commit()

    return PredictionOut(entity_id=entity_id, probability=prob)
