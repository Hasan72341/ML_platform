from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.db.models import Feature
from app.schemas.feature import FeatureIn
from app.deps import get_current_user

router = APIRouter(prefix="/features", tags=["features"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("")
def push_features(
    payload: FeatureIn,
    user: str = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    for k, v in payload.features.items():
        db.add(
            Feature(
                entity_id=payload.entity_id,
                feature_name=k,
                feature_value=v
            )
        )
    db.commit()
    return {"status": "stored"}
