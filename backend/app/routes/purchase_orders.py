from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import PurchaseOrder
from ..schemas import POCreate
from app.crud import calculate_total
from app.mongo import collection  # optional (MongoDB)

router = APIRouter(tags=["Purchase Orders"])

# DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE PO
@router.post("/create-po")
def create_po(data: POCreate, db: Session = Depends(get_db)):
    try:
        # Calculate total with tax
        total = calculate_total(data.items)

        # Create PO
        po = PurchaseOrder(
            ref_no=data.ref_no,
            vendor_id=data.vendor_id,
            total_amount=total,
            status="Pending"
        )

        db.add(po)
        db.commit()
        db.refresh(po)

        # (Optional) Store AI logs in MongoDB
        try:
            for item in data.items:
                collection.insert_one({
                    "product": item.get("name", "Unknown"),
                    "desc": f"Auto generated description for {item.get('name', '')}"
                })
        except Exception:
            pass  # Mongo fail hone pe bhi main flow continue

        return {
            "message": "PO created successfully",
            "po_id": po.id,
            "total": total
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# GET ALL POs
@router.get("/purchase-orders")
def get_pos(db: Session = Depends(get_db)):
    try:
        pos = db.query(PurchaseOrder).all()

        result = []
        for po in pos:
            result.append({
                "ref_no": po.ref_no,
                "vendor_id": po.vendor_id,
                "vendor_name": po.vendor.name if po.vendor else None,  # safe join
                "total_amount": po.total_amount,
                "status": po.status
            })

        return result

    except Exception:
        raise HTTPException(status_code=500, detail="Error fetching purchase orders")