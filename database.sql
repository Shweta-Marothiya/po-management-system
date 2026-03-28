-- Vendors Table
CREATE TABLE vendors (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    contact VARCHAR(100),
    rating FLOAT
);

-- Products Table
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    sku VARCHAR(50),
    unit_price FLOAT,
    stock INT
);

-- Purchase Orders Table
CREATE TABLE purchase_orders (
    id SERIAL PRIMARY KEY,
    ref_no VARCHAR(50),
    vendor_id INT REFERENCES vendors(id),
    total_amount FLOAT,
    status VARCHAR(50)
);

-- PO Items Table
CREATE TABLE po_items (
    id SERIAL PRIMARY KEY,
    po_id INT REFERENCES purchase_orders(id),
    product_id INT REFERENCES products(id),
    price FLOAT,
    qty INT
);

INSERT INTO products (name, sku, unit_price, stock)
VALUES 
('Laptop', 'LAP123', 50000, 10),
('Mouse', 'MOU456', 500, 50),
('Keyboard', 'KEY789', 1500, 30);