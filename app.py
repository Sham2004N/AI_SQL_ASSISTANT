# Import Libraries

import streamlit as st  #used to create UI
import pandas as pd     #used to stored SQL data in dataframe
import requests         #used to communicate of with Ollama
from sqlalchemy import create_engine  #used to connect python with PostgreSQL
import plotly.express as px      #Creates charts automatically.

# PostgreSQL Connection  python->PostgreSQL

engine = create_engine(
    "postgresql://postgres:Sham%402004@localhost:5432/AI_SQL_Assistant"
)

# Streamlit Page

st.set_page_config(page_title="AI SQL Assistant")
st.title("🤖 AI SQL Assistant")
st.write("Ask questions in natural language.")

# User Input

question = st.text_input(
    "Enter your question:"
)

# Button Click  (GENERATING BUTTON WITHOUT THIS NOTHING HAPPEN)

if st.button("Generate Answer"):

    # Database Schema (LLM doesn't know your database we tell this so, llm can generate correct SQL)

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

    # Prompt for LLM (This is the most important part.You are instructing the LLM:
    # Act as PostgreSQL expert.Return only SQL.Do not explain.Without prompt engineering:LLM may give explanation.)

    prompt = f"""
You are a PostgreSQL expert.

Database Schema:
{schema}

Rules:
1. Return ONLY SQL query.
2. Do NOT explain anything.
3. Do NOT use markdown.
4. Output must start with SELECT.

Question:
{question}
"""

    # Call Ollama (Streamlit>  Prompt>  Ollama>  Llama 3.2>  SQL Query)

    response = requests.post(                    #Sends a prompt to Llama
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2:1b",
            "prompt": prompt,
            "stream": False
        }
    )

    # Extract SQL

    sql_query = response.json()["response"]   # This line extraceted the sql data like SELECT*** and stored in sql_query

    start = sql_query.upper().find("SELECT")

    if start != -1:
        sql_query = sql_query[start:]

    sql_query = sql_query.replace("```sql", "")
    sql_query = sql_query.replace("```", "")
    sql_query = sql_query.strip()

    # Show SQL
    st.subheader("Generated SQL")
    st.code(sql_query, language="sql")

    # Safety Check 
    if not sql_query.lower().startswith("select"):  #Prevent dangerous queries, like drop or delete table like. These can destroy database.
        st.error("Only SELECT query allowed")
        st.stop()

    # Execute Query
    try:

        df = pd.read_sql(sql_query, engine)  #python exacute this and stored this in df (dataframe)

        # Show Results
        st.subheader("Results")
        st.dataframe(df)

        # Download CSV
        
        csv = df.to_csv(index=False)

        st.download_button(
            label="Download CSV",
            data=csv,
            file_name="results.csv",
            mime="text/csv"
        )

        # Create Chart  (plotly can create charts that are numeric)
        numeric_columns = df.select_dtypes(
            include=["int64", "float64"]
        ).columns

        if len(df.columns) >= 2 and len(numeric_columns) > 0:

            x_column = df.columns[0]
            y_column = numeric_columns[0]

            fig = px.bar(
                df,
                x=x_column,
                y=y_column,
                title=f"{y_column} by {x_column}"
            )

            st.subheader("Chart")

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        # AI Insights (First LLM generated SQL. Now LLM acts as a Data Analyst.)

        insight_prompt = f"""
You are a business analyst.

Analyze this data and provide 3 business insights.

{df.to_string()}
"""

        insight_response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2:1b",
                "prompt": insight_prompt,
                "stream": False
            }
        )

        insights = insight_response.json()["response"]

        st.subheader("AI Insights")

        st.write(insights)

    except Exception as e:

        st.error(f"Error: {str(e)}")