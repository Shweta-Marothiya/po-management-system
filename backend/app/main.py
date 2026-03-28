from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from .routes import vendors, products, purchase_orders
from .auth import create_token
from app.routes import products, vendors


app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create Tables
Base.metadata.create_all(bind=engine)

# Login API
@app.post("/login")
def login():
    token = create_token({"user": "admin"})
    return {"access_token": token}

# Routes
app.include_router(vendors.router)
app.include_router(products.router)
app.include_router(purchase_orders.router)