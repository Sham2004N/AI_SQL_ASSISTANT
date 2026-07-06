from sqlalchemy import create_engine    #Used to connect Python with PostgreSQL.
import pandas as pd              #Used to store SQL results in a DataFrame.

engine = create_engine(           #Creates a connection between Python and PostgreSQL.
    "postgresql://postgres:Sham%402004@localhost:5432/AI_SQL_Assistant"
)

query = """
SELECT *
FROM customers
WHERE city = 'Pune';
"""

df = pd.read_sql(query, engine)

print(df)