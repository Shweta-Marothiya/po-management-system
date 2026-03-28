from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import Product
from ..schemas import ProductCreate

router = APIRouter(prefix="/products", tags=["Products"])


# DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Create Product
@router.post("/")
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    try:
        new_product = Product(**product.dict())
        db.add(new_product)
        db.commit()
        db.refresh(new_product)
        return new_product
    except Exception as e:
        print("Error creating product:", e)
        raise HTTPException(status_code=00, detail="Error creating product")


# Get All Products
@router.get("/")
def get_products(db: Session = Depends(get_db)):
    try:
        products = db.query(Product).all()   # ✅ CORRECT
        return products
    except Exception as e:
        print("Error fetching products:", e)
        raise HTTPException(status_code=500, detail="Error fetching products")