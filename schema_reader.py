from sqlalchemy import create_engine, inspect

print("Script Started")

DB_USER = "postgres"
DB_PASSWORD = "YOUR_PASSWORD"   # @ becomes %40
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "AI_SQL_Assistant"

engine = create_engine(
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

print("Connection Created")

inspector = inspect(engine)

tables = inspector.get_table_names()

print("Tables Found:")
print(tables)

for table in tables:
    print(f"\nTable: {table}")

    columns = inspector.get_columns(table)

    for col in columns:
        print(f" - {col['name']} ({col['type']})")