from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from database import get_db
import models


router = APIRouter(prefix="/products")

@router.get("/")
def get_products(db: Session=Depends(get_db)):
    return db.query(models.Product).all()

# @router.get("/carousel-images")
# def get_carousel(db: Session = Depends(get_db)):
#     return db.query(models.CarouselImage).all()