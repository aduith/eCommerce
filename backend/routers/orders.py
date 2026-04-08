from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from database import get_db
import models

router = APIRouter(prefix="/orders")

@router.post("/checkout")
def checkout(user_id: int, db: Session=Depends(get_db)):
    items = db.query(models.CartItem).filter_by(user_id=user_id).all()
    if not items:
        raise HTTPException(status_code=400, detail="Cart is empty")
    
    total = sum(i.product.price * i.quantity for i in items)
    order = models.Order(user_id=user_id, total=total)
    db.add(order)
    db.commit()
    return {"message": "Order placed successfully"}
