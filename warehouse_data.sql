INSERT INTO dim_date VALUES
(20240101,'2024-01-01','Monday',1,1,'January','Q1',2024,FALSE),
(20240102,'2024-01-02','Tuesday',2,1,'January','Q1',2024,FALSE),
(20240103,'2024-01-03','Wednesday',3,1,'January','Q1',2024,FALSE),
(20240104,'2024-01-04','Thursday',4,1,'January','Q1',2024,FALSE),
(20240105,'2024-01-05','Friday',5,1,'January','Q1',2024,FALSE);

-- Insert into dim_product
INSERT INTO dim_product (product_id, product_name, category, subcategory, unit_price) VALUES
('P001','Dell Inspiron 15','Electronics','Laptops',55000),
('P002','HP Pavilion 14','Electronics','Laptops',62000),
('P003','Apple iPhone 13','Electronics','Smartphones',70000),
('P004','Samsung Galaxy S21','Electronics','Smartphones',65000),
('P005','Sony Headphones','Electronics','Accessories',8000),

('P006','Nike Running Shoes','Fashion','Footwear',4500),
('P007','Adidas Sneakers','Fashion','Footwear',5000),
('P008','Levi’s Jeans','Fashion','Clothing',3000),
('P009','Puma T-Shirt','Fashion','Clothing',1800),
('P010','Woodland Jacket','Fashion','Clothing',6000),

('P011','Prestige Cooker','Home','Kitchen',3500),
('P012','Philips Mixer','Home','Kitchen',4200),
('P013','Ikea Study Table','Home','Furniture',12000),
('P014','Godrej Almirah','Home','Furniture',18000),
('P015','Urban Ladder Sofa','Home','Furniture',75000);

-- Insert into dim_customer
INSERT INTO dim_customer (customer_id, customer_name, city, state, customer_segment) VALUES
('C001','Amit Sharma','Mumbai','Maharashtra','Retail'),
('C002','Neha Verma','Delhi','Delhi','Corporate'),
('C003','Rahul Mehta','Bangalore','Karnataka','Retail'),
('C004','Pooja Singh','Pune','Maharashtra','Online'),
('C005','Vikram Patel','Ahmedabad','Gujarat','Corporate'),
('C006','Anjali Gupta','Jaipur','Rajasthan','Retail'),
('C007','Rohit Kumar','Chennai','Tamil Nadu','Online'),
('C008','Sneha Iyer','Coimbatore','Tamil Nadu','Retail'),
('C009','Arjun Nair','Kochi','Kerala','Corporate'),
('C010','Kavita Joshi','Indore','Madhya Pradesh','Retail'),
('C011','Suresh Reddy','Hyderabad','Telangana','Online'),
('C012','Meena Das','Kolkata','West Bengal','Corporate');

-- Insert into fact_sales
INSERT INTO fact_sales 
(date_key, product_key, customer_key, quantity_sold, unit_price, discount_amount, total_amount)
VALUES
(20240101, 1, 1, 1, 55000, 0, 55000),
(20240101, 2, 2, 1, 62000, 2000, 60000),
(20240102, 3, 3, 2, 70000, 5000, 135000),
(20240102, 4, 4, 1, 65000, 0, 65000),
(20240103, 5, 5, 3, 8000, 0, 24000),
(20240103, 6, 6, 2, 4500, 0, 9000),
(20240104, 7, 7, 1, 5000, 500, 4500),
(20240104, 8, 8, 2, 3000, 0, 6000),
(20240105, 1, 9, 1, 55000, 5000, 50000),
(20240105, 3, 10, 1, 70000, 0, 70000);

-- Insert into fact_sales
INSERT INTO fact_sales 
(date_key, product_key, customer_key, quantity_sold, unit_price, discount_amount, total_amount)
VALUES
(20240101, 1, 1, 1, 55000, 0, 55000),
(20240101, 2, 2, 1, 62000, 2000, 60000),
(20240102, 3, 3, 2, 70000, 5000, 135000),
(20240102, 4, 4, 1, 65000, 0, 65000),
(20240103, 5, 5, 3, 8000, 0, 24000),
(20240103, 6, 6, 2, 4500, 0, 9000),
(20240104, 7, 7, 1, 5000, 500, 4500),
(20240104, 8, 8, 2, 3000, 0, 6000),
(20240105, 1, 9, 1, 55000, 5000, 50000),
(20240105, 3, 10, 1, 70000, 0, 70000);
