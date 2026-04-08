from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models, schemas
from dependencies import get_current_user

router = APIRouter(prefix="/favorites", tags=["Favorites"]) 

@router.post("/toggle")
def toggle_favorite(fav: schemas.FavoriteBase, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    # Check if already exists
    existing = db.query(models.Favorite).filter(
        models.Favorite.user_id == current_user.id,
        models.Favorite.product_id == fav.product_id
    ).first()

    if existing:
        db.delete(existing)
        db.commit()
        return {"is_favorite": False}
    
    new_fav = models.Favorite(user_id=current_user.id, product_id=fav.product_id)
    db.add(new_fav)
    db.commit()
    return {"is_favorite": True}

@router.get("/")
def get_favorites(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    favs = db.query(models.Favorite).filter(models.Favorite.user_id == current_user.id).all()
    return [f.product for f in favs] # Returns full product details