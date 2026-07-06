# 🤖 AI SQL Assistant

An AI-powered SQL Assistant that converts **Natural Language** into **PostgreSQL queries** using **Llama 3.2 (Ollama)**, executes the queries on a real PostgreSQL database, and displays results with **interactive charts** and **AI-generated business insights**.

---

## 🚀 Features

- 💬 Natural Language to SQL conversion
- 🗄️ Real PostgreSQL database integration
- 🤖 AI-powered SQL generation using Llama 3.2 (Ollama)
- 📊 Interactive data visualization with Plotly
- 📋 Displays generated SQL query
- 📈 AI-generated business insights
- 🌐 User-friendly Streamlit interface
- 🔒 Executes only SELECT queries for database safety

---

## 🛠️ Tech Stack

- Python
- Streamlit
- PostgreSQL
- SQLAlchemy
- Pandas
- Plotly
- Ollama
- Llama 3.2
- Requests

---

## 📂 Project Structure

```
AI_SQL_Assistant/
│
├── app.py
├── database.py
├── llm.py
├── query_executor.py
├── schema_reader.py
├── generate_data.py
├── requirements.txt
├── README.md
└── screenshots/
```

---

## ⚙️ How It Works

```
User Question
      │
      ▼
Streamlit Interface
      │
      ▼
Llama 3.2 (Ollama)
      │
      ▼
Generate SQL Query
      │
      ▼
PostgreSQL Database
      │
      ▼
Pandas DataFrame
      │
      ▼
Interactive Chart
      │
      ▼
AI Business Insights
```

---


### AI Insights

<img width="422" height="724" alt="Screenshot 2026-06-21 150331" src="https://github.com/user-attachments/assets/338f34d8-54e1-4160-9e81-1b22ee36b7b0" />


## 📥 Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/AI-SQL-Assistant.git

cd AI-SQL-Assistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

### Install Requirements

```bash
pip install -r requirements.txt
```

---

## 🗄️ PostgreSQL Setup

1. Install PostgreSQL.
2. Create a database named:

```
AI_SQL_Assistant
```

3. Create the required tables:

- customers
- products
- orders

4. Populate the database using:

```
generate_data.py
```

---

## ▶️ Run Ollama

Start Ollama:

```bash
ollama serve
```

Pull the model:

```bash
ollama pull llama3.2:1b
```

---

## ▶️ Run Application

```bash
streamlit run app.py
```

Open:

```
http://localhost:8501
```

---

## 💡 Sample Questions

```
Show all customers from Pune.

Show the top 10 most expensive products.

Count the total number of customers.

Show products with price greater than 1000.

Show all orders placed after 2024-01-01.
```

---

## 📈 Future Improvements

- User Authentication
- Role-Based Access Control
- Multi-Database Support (MySQL, SQL Server)
- Export Reports (PDF/Excel)
- Dashboard Analytics
- Voice-to-SQL
- Docker Deployment
- Cloud Deployment

---

## 📚 Skills Demonstrated

- Prompt Engineering
- Large Language Models (LLMs)
- Natural Language to SQL
- PostgreSQL
- SQL Query Execution
- Data Visualization
- AI-powered Business Insights
- Streamlit Application Development
- REST API Integration

---

## 👨‍💻 Author

**Shyamkumar Nhavkar**

📧 Email: nhavkarsham@gmail.com

💼 LinkedIn:
https://www.linkedin.com/in/shyamnhavkar

---

⭐ If you found this project useful, don't forget to star the repository!
