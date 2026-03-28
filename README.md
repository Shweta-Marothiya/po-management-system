# PO Management System

## Tech Stack
- Backend: FastAPI, PostgreSQL
- Frontend: HTML, CSS, Bootstrap, JS
- Auth: JWT

## Features
- Create Purchase Order
- Vendor & Product Management
- Dynamic Add Row UI
- Auto Price Fill
- 5% Tax Calculation

## How to Run

### Backend
cd backend
uvicorn app.main:app --reload

### Frontend
Open login.html with Live Server

## API Endpoints
- GET /vendors/
- GET /products/
- POST /create-po

## DB Design
- Vendors (1) → PurchaseOrders (Many)
- Products (1) → PO Items (Many)
