from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import Vendor
from ..schemas import VendorCreate
from fastapi import HTTPException

router = APIRouter(prefix="/vendors", tags=["Vendors"])

def get_db():
    db = SessionLocal()
    yield db
    db.close()

@router.post("/")
def create_vendor(vendor: VendorCreate, db: Session = Depends(get_db)):
    v = Vendor(**vendor.dict())
    db.add(v)
    db.commit()
    return v

@router.get("/")
def get_vendors(db: Session = Depends(get_db)):
    try:
        return db.query(Vendor).all()
    except Exception:
        raise HTTPException(status_code=500, detail="Error fetching vendors")