# Star Schema Design for FlexiMart Data Warehouse

## Section 1: Schema Overview

### FACT TABLE: fact_sales
**Grain:** One row per product per order line item  
**Business Process:** Sales transactions

**Measures (Numeric Facts):**
- quantity_sold: Number of units sold
- unit_price: Price per unit at time of sale
- discount_amount: Discount applied to the sale
- total_amount: Final amount (quantity × unit_price − discount)

**Foreign Keys:**
- date_key → dim_date
- product_key → dim_product
- customer_key → dim_customer

---

### DIMENSION TABLE: dim_date
**Purpose:** Enables time-based analysis of sales  
**Type:** Conformed dimension

**Attributes:**
- date_key (PK): Surrogate key (integer in YYYYMMDD format)
- full_date: Actual calendar date
- day_of_week: Monday, Tuesday, etc.
- month: Numeric month (1–12)
- month_name: January, February, etc.
- quarter: Q1, Q2, Q3, Q4
- year: 2023, 2024, etc.
- is_weekend: Boolean (True/False)

---

### DIMENSION TABLE: dim_product
**Purpose:** Stores product-related descriptive attributes  
**Type:** Descriptive dimension

**Attributes:**
- product_key (PK): Surrogate key
- product_id: Natural product identifier from source system
- product_name: Name of the product
- category: Product category (e.g., Electronics, Fashion)
- subcategory: More specific product type (e.g., Smartphones, Laptops)
- brand: Manufacturer or brand name
- price: Current listed price
- stock_quantity: Available stock
- is_active: Indicates whether product is still sold

---

### DIMENSION TABLE: dim_customer
**Purpose:** Stores customer-related descriptive attributes  
**Type:** Descriptive dimension

**Attributes:**
- customer_key (PK): Surrogate key
- customer_id: Natural customer identifier from source system
- first_name: Customer first name
- last_name: Customer last name
- email: Customer email address
- phone: Standardized phone number
- city: City of residence
- registration_date: Date customer registered
- is_active: Indicates whether customer is active

---

## Section 2: Design Decisions

This star schema is designed at the transaction line-item level, meaning each row in the fact table represents one product in a single order. This granularity allows highly detailed analysis such as product-level performance, customer buying behavior, and daily revenue trends. Choosing a finer grain ensures that both high-level summaries and detailed drill-down reports can be generated from the same dataset.

Surrogate keys are used instead of natural keys because they provide consistency, improve performance, and isolate the data warehouse from changes in source systems. Natural keys such as product IDs or customer IDs may change or contain business meaning, whereas surrogate keys remain stable and optimize joins between fact and dimension tables.

This design supports both drill-down and roll-up operations. Analysts can roll up data by month, quarter, or category for strategic reporting, or drill down to individual customers, products, or dates for operational insights. The separation of facts and dimensions simplifies querying and enhances analytical performance.

---

## Section 3: Sample Data Flow

### Source Transaction:
Order #101, Customer "John Doe", Product "Laptop", Qty: 2, Price: 50000

### Data Warehouse Representation:

**fact_sales**
{
date_key: 20240115,
product_key: 5,
customer_key: 12,
quantity_sold: 2,
unit_price: 50000,
discount_amount: 0,
total_amount: 100000
}


**dim_date**


{
date_key: 20240115,
full_date: '2024-01-15',
day_of_week: 'Monday',
month: 1,
month_name: 'January',
quarter: 'Q1',
year: 2024,
is_weekend: false
}


**dim_product**


{
product_key: 5,
product_id: 'P005',
product_name: 'Laptop',
category: 'Electronics',
subcategory: 'Computers',
brand: 'Dell',
price: 50000,
stock_quantity: 30,
is_active: true
}


**dim_customer**


{
customer_key: 12,
customer_id: 'C012',
first_name: 'John',
last_name: 'Doe',
city: 'Mumbai',
email: 'john@example.com
',
is_active: true
}

