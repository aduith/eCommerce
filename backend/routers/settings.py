from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
import models

router = APIRouter(prefix="/settings", tags=["settings"])

@router.get("/logo")
def get_logo(db: Session = Depends(get_db)):

    settings = db.query(models.StoreSettings).first()
    if settings:
        return {"logo_url": settings.logo_url}

    return {"logo_url": "https://via.placeholder.com/150x50?text=My+Logo"}

@router.get("/carousel-images")
def get_carousel_image(db: Session = Depends(get_db)):
    images = db.query(models.CarouselImage).all()
    return images