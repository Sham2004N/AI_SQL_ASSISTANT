import requests

schema = """
customers(
customer_id,
customer_name,
city
)

products(
product_id,
product_name,
category,
price
)

orders(
order_id,
customer_id,
product_id,
quantity,
order_date
)
"""

question = "Show all customers from Pune"

prompt = f"""
You are a PostgreSQL expert.

Database Schema:
{schema}

Generate ONLY SQL query.
Do not explain.

Question:
{question}
"""

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3.2:1b",
        "prompt": prompt,
        "stream": False
    }
)

sql_query = response.json()["response"]

print(sql_query)