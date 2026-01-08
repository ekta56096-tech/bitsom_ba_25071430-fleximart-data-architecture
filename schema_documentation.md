# Database Schema Documentation – Fleximart

## 1. Entity–Relationship Description

### ENTITY: customers  
**Purpose:** Stores customer information for all registered users.

**Attributes:**  
- customer_id (INT, Primary Key): Unique identifier for each customer  
- first_name (VARCHAR): Customer’s first name  
- last_name (VARCHAR): Customer’s last name  
- email (VARCHAR, UNIQUE): Customer’s email address  
- phone (VARCHAR): Standardized contact number  
- city (VARCHAR): Customer’s city  
- registration_date (DATE): Date when the customer registered  

**Relationships:**  
- One customer can place MANY orders  
- Relationship: customers (1) → orders (M)

---

### ENTITY: products  
**Purpose:** Stores information about products available for sale.

**Attributes:**  
- product_id (INT, Primary Key): Unique identifier for each product  
- product_name (VARCHAR): Name of the product  
- category (VARCHAR): Product category (standardized)  
- price (DECIMAL): Product price  
- stock_quantity (INT): Available stock quantity  

**Relationships:**  
- One product can appear in MANY order items  
- Relationship: products (1) → order_items (M)

---

### ENTITY: orders  
**Purpose:** Stores customer order transactions.

**Attributes:**  
- order_id (INT, Primary Key): Unique identifier for each order  
- customer_id (INT, Foreign Key): References customers.customer_id  
- order_date (DATE): Date of the order  
- total_amount (DECIMAL): Total order value  
- status (VARCHAR): Order status (e.g., Completed, Pending)  

**Relationships:**  
- Each order belongs to ONE customer  
- One order can contain MANY order items  
- Relationships: customers (1) → orders (M), orders (1) → order_items (M)

---

### ENTITY: order_items  
**Purpose:** Stores item-level details for each order.

**Attributes:**  
- order_item_id (INT, Primary Key): Unique identifier for each order item  
- order_id (INT, Foreign Key): References orders.order_id  
- product_id (INT, Foreign Key): References products.product_id  
- quantity (INT): Number of units ordered  
- unit_price (DECIMAL): Price per unit at time of purchase  
- subtotal (DECIMAL): quantity × unit_price  

**Relationships:**  
- Each order item belongs to ONE order  
- Each order item references ONE product  

---

## 2. Normalization Explanation (3NF)

The database schema is designed in **Third Normal Form (3NF)** to eliminate redundancy and maintain data integrity.  

Each table contains attributes that depend only on the primary key. In the **customers** table, attributes such as first_name, last_name, email, phone, city, and registration_date depend solely on customer_id. There are no transitive dependencies between non-key attributes.  

In the **products** table, product_name, category, price, and stock_quantity are directly dependent on product_id. No attribute depends on another non-key attribute.  

The **orders** table ensures that order details depend only on order_id, while customer information is stored separately in the customers table, avoiding duplication.  

The **order_items** table resolves the many-to-many relationship between orders and products. Attributes such as quantity, unit_price, and subtotal depend only on order_item_id. Product and order details are referenced through foreign keys, not repeated.  

This design avoids:
- **Update anomalies:** Product or customer information is updated in only one place.  
- **Insert anomalies:** Orders and products can be added independently.  
- **Delete anomalies:** Deleting an order does not remove customer or product data.  

Therefore, the schema satisfies **1NF (atomic values), 2NF (no partial dependency), and 3NF (no transitive dependency)**.

---

## 3. Sample Data Representation

### customers

| customer_id | first_name | last_name | email              | phone           | city     | registration_date |
|------------|-----------|-----------|-------------------|----------------|----------|-------------------|
| 1          | Ekta      | Yadav     | ekta@gmail.com    | +91-9876543210 | Delhi    | 2023-01-12        |
| 2          | Rahul     | Sharma    | rahul@gmail.com   | +91-9123456789 | Mumbai   | 2023-02-20        |

---

### products

| product_id | product_name | category     | price  | stock_quantity |
|-----------|-------------|--------------|--------|----------------|
| 1         | Laptop      | Electronics  | 55000  | 20             |
| 2         | T-Shirt     | Fashion      | 999    | 50             |

---

### orders

| order_id | customer_id | order_date | total_amount | status     |
|---------|-------------|------------|--------------|-----------|
| 1       | 1           | 2023-03-10 | 55999        | Completed |
| 2       | 2           | 2023-03-15 | 999          | Pending   |

---

### order_items

| order_item_id | order_id | product_id | quantity | unit_price | subtotal |
|--------------|----------|-----------|---------|------------|----------|
| 1            | 1        | 1         | 1       | 55000      | 55000    |
| 2            | 2        | 2         | 1       | 999        | 999      |

---
