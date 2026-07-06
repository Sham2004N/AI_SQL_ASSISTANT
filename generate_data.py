from faker import Faker
from random import randint, choice
from sqlalchemy import create_engine
import pandas as pd

# ---------------------------
# Database Connection
# ---------------------------

engine = create_engine(
    "postgresql://postgres:Sham%402004@localhost:5432/AI_SQL_Assistant"
)

fake = Faker()

# ---------------------------
# Customers
# ---------------------------

customers = []

for i in range(2000):

    customers.append({
        "customer_name": fake.name(),
        "city": fake.city()
    })

customers_df = pd.DataFrame(customers)

print("Customers Created")

# ---------------------------
# Products
# ---------------------------

categories = [
    "Electronics",
    "Clothing",
    "Books",
    "Sports",
    "Home"
]

products = []

for i in range(1000):

    products.append({
        "product_name": fake.word().capitalize(),
        "category": choice(categories),
        "price": randint(100, 50000)
    })

products_df = pd.DataFrame(products)

print("Products Created")

# ---------------------------
# Orders
# ---------------------------

orders = []

for i in range(50000):

    orders.append({
        "customer_id": randint(1, 2000),
        "product_id": randint(1, 1000),
        "quantity": randint(1, 10),
        "order_date": fake.date_between(
            start_date="-2y",
            end_date="today"
        )
    })

orders_df = pd.DataFrame(orders)

print("Orders Created")

# ---------------------------
# Insert into PostgreSQL
# ---------------------------

customers_df.to_sql(
    "customers",
    engine,
    if_exists="append",
    index=False
)

products_df.to_sql(
    "products",
    engine,
    if_exists="append",
    index=False
)

orders_df.to_sql(
    "orders",
    engine,
    if_exists="append",
    index=False
)

print("Data Inserted Successfully") 