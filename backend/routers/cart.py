from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models
import schemas
from dependencies import get_current_user 

router = APIRouter(prefix="/cart", tags=["Cart"])

@router.post("/add")
def add_to_cart(cart_item: schemas.CartAdd, db: Session = Depends(get_db), 
    current_user: models.User = Depends(get_current_user)):
    
    # To check if the product actually exists
    product = db.query(models.Product).filter(models.Product.id == cart_item.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    # To check if this specific user already has this product in their cart
    existing_item = db.query(models.CartItem).filter(
        models.CartItem.user_id == current_user.id,
        models.CartItem.product_id == cart_item.product_id
    ).first()

    if existing_item:
        # To increase the quantity if it is already existing in cart.
        existing_item.quantity += cart_item.quantity
        db.commit()
        db.refresh(existing_item)
        return {"message": "Cart updated", "cart_item": existing_item}
    
    else:
        # If it is not existing, create a new CartItem.
        new_item = models.CartItem(
            user_id=current_user.id,  # Comes from the token (dependencies.py).
            product_id=cart_item.product_id, # Comes from the request body.
            quantity=cart_item.quantity # This too from request body.
        )
        db.add(new_item)
        db.commit()
        db.refresh(new_item)
        return {"message": "Item added to cart", "cart_item": new_item}
    

@router.get("/")
def get_cart(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    
    cart_items = db.query(models.CartItem).filter(models.CartItem.user_id == current_user.id).order_by(models.CartItem.id).all()
    
    return [
        {
            "id": item.product.id,
            "name": item.product.name,
            "price": item.product.price,
            "image_url": item.product.image_url,
            "cart_item_id": item.id,
            "quantity": item.quantity,
        }
        for item in cart_items
    ]


@router.get("/count")
def get_cart_count(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):

    count = db.query(models.CartItem).filter(models.CartItem.user_id == current_user.id).count()
    return {"count": count}


@router.delete("/remove/{cart_item_id}")
def remove_from_cart(cart_item_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    item = db.query(models.CartItem).filter(models.CartItem.id == cart_item_id, models.CartItem.user_id == current_user.id).first()

    if not item:
        raise HTTPException(status_code=404, detail="Item not found in your cart")
    
    db.delete(item)
    db.commit()
    return {"message": "Item removed from cart"}

@router.put("/update")
def update_quantity(item: schemas.CartUpdate, db: Session = Depends(get_db)):
    cart_item = db.query(models.CartItem).filter(models.CartItem.id == item.cart_item_id).first()
    if cart_item:
        cart_item.quantity = item.quantity
        db.commit()
        return {"message": "Updated"}
    raise HTTPException(status_code=404)


@router.delete("/clear")
def clear_cart(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    """
    Deletes all items from the current user's cart after a successful order.
    """
    db.query(models.CartItem).filter(models.CartItem.user_id == current_user.id).delete()
    db.commit()
    return {"message": "Cart cleared successfully"}
