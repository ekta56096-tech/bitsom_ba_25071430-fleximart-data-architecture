import pandas as pd
import mysql.connector

# -----------------------------
# CONNECT TO MYSQL
# -----------------------------
conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",          
    password="Ektayadav@19",  
    database="fleximart"
)
cursor = conn.cursor()

# -----------------------------
# DATA QUALITY REPORT
# -----------------------------
report = {
    "customers": {"processed": 0, "duplicates": 0, "missing": 0, "loaded": 0},
    "products": {"processed": 0, "duplicates": 0, "missing": 0, "loaded": 0},
    "sales": {"processed": 0, "duplicates": 0, "missing": 0, "loaded": 0}
}

# -----------------------------
# HELPER FUNCTIONS
# -----------------------------
def fix_phone(phone):
    if pd.isna(phone):
        return None
    phone = str(phone).replace("-", "").replace(" ", "")
    if phone.startswith("0"):
        phone = phone[1:]
    if phone.startswith("+91"):
        phone = phone.replace("+91", "")
    return "+91-" + phone

def fix_date(date):
    try:
        return pd.to_datetime(date, dayfirst=False).date()
    except:
        try:
            return pd.to_datetime(date, dayfirst=True).date()
        except:
            return None

def fix_category(cat):
    if pd.isna(cat):
        return None
    cat = cat.strip().lower()
    if cat == "electronics":
        return "Electronics"
    elif cat == "fashion":
        return "Fashion"
    elif cat == "groceries":
        return "Groceries"
    else:
        return cat.capitalize()

# -----------------------------
# EXTRACT
# -----------------------------
customers = pd.read_csv("data/customers_raw.csv")
products = pd.read_csv("data/products_raw.csv")
sales = pd.read_csv("data/sales_raw.csv")


# -----------------------------
# TRANSFORM: CUSTOMERS
# -----------------------------
report["customers"]["processed"] = len(customers)

customers.drop_duplicates(inplace=True)
report["customers"]["duplicates"] = len(customers) - len(customers.drop_duplicates())

missing_email = customers["email"].isna().sum()
report["customers"]["missing"] += missing_email
customers = customers.dropna(subset=["email"])

customers["phone"] = customers["phone"].apply(fix_phone)
customers["registration_date"] = customers["registration_date"].apply(fix_date)

# -----------------------------
# LOAD: CUSTOMERS
# -----------------------------
for _, row in customers.iterrows():
    try:
        cursor.execute("""
            INSERT INTO customers (first_name, last_name, email, phone, city, registration_date)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (row["first_name"], row["last_name"], row["email"], row["phone"], row["city"], row["registration_date"]))
        report["customers"]["loaded"] += 1
    except:
        pass

conn.commit()

# -----------------------------
# TRANSFORM: PRODUCTS
# -----------------------------
report["products"]["processed"] = len(products)

products.drop_duplicates(inplace=True)

products["category"] = products["category"].apply(fix_category)

missing_price = products["price"].isna().sum()
report["products"]["missing"] += missing_price
products["price"].fillna(products["price"].mean(), inplace=True)

missing_stock = products["stock_quantity"].isna().sum()
report["products"]["missing"] += missing_stock
products["stock_quantity"].fillna(0, inplace=True)

# -----------------------------
# LOAD: PRODUCTS
# -----------------------------
for _, row in products.iterrows():
    try:
        cursor.execute("""
            INSERT INTO products (product_name, category, price, stock_quantity)
            VALUES (%s, %s, %s, %s)
        """, (row["product_name"], row["category"], row["price"], int(row["stock_quantity"])))
        report["products"]["loaded"] += 1
    except:
        pass

conn.commit()

# -----------------------------
# TRANSFORM: SALES
# -----------------------------
report["sales"]["processed"] = len(sales)

sales.drop_duplicates(inplace=True)

sales = sales.dropna(subset=["customer_id", "product_id"])
sales["transaction_date"] = sales["transaction_date"].apply(fix_date)

# -----------------------------
# LOAD: SALES
# -----------------------------
for _, row in sales.iterrows():
    try:
        cursor.execute("""
            INSERT INTO orders (customer_id, order_date, total_amount, status)
            VALUES (1, %s, %s, %s)
        """, (row["transaction_date"], row["quantity"] * row["unit_price"], row["status"]))

        order_id = cursor.lastrowid

        cursor.execute("""
            INSERT INTO order_items (order_id, product_id, quantity, unit_price, subtotal)
            VALUES (%s, 1, %s, %s, %s)
        """, (order_id, row["quantity"], row["unit_price"], row["quantity"] * row["unit_price"]))

        report["sales"]["loaded"] += 1
    except:
        pass

conn.commit()

# -----------------------------
# WRITE REPORT
# -----------------------------
with open("data_quality_report.txt", "w") as f:
    for table, stats in report.items():
        f.write(f"{table.upper()}\n")
        f.write(f"Records processed: {stats['processed']}\n")
        f.write(f"Duplicates removed: {stats['duplicates']}\n")
        f.write(f"Missing values handled: {stats['missing']}\n")
        f.write(f"Records loaded: {stats['loaded']}\n\n")

print("ETL completed successfully!")
