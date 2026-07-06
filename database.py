from sqlalchemy import create_engine       #Used to connect Python with PostgreSQL.
import pandas as pd          #Used to store SQL query results in a DataFrame.

DB_USER = "postgres"           #These variables store database connection details
DB_PASSWORD = "YOUR_PASSWORD"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "AI_SQL_Assistant"

engine = create_engine(          #After this line, Python can communicate with PostgreSQL.
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

query = "SELECT * FROM customers"     #Fetch all SQL data and stored in dataframe

df = pd.read_sql(query, engine)

print(df)

#Database Credentials -> create_engine() -> Connect PostgreSQL -> Write SQL Query -> Execute Query -> Store Result in DataFrame -> Print Result