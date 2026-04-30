# 🤖 AI-Powered CRUD Agent (LangGraph + FastAPI + PostgreSQL)

This project is an **AI-driven CRUD application** where natural language queries are converted into database operations using a tool-based agent built with **LangGraph**.

---

## 🚀 Features

* 🧠 Natural Language → Database Operations
* 🔧 Tool-based architecture (Create, Read, Update, Delete)
* ⚡ FastAPI backend
* 🗄️ PostgreSQL with SQLAlchemy ORM
* 🔁 LangGraph-based decision flow
* 📦 Modular and scalable structure

---

## 🧱 Tech Stack

* **Backend:** FastAPI
* **Agent Framework:** LangGraph
* **LLM:** Ollama (qwen3.5:2b) / Groq 
* **Database:** PostgreSQL
* **ORM:** SQLAlchemy
* **Validation:** Pydantic

---

## 📁 Project Structure

```
crud-agent/
│
├── app/
│   ├── main.py                # FastAPI entrypoint
│   │
│   ├── agent/
│   │   ├── graph.py           # LangGraph flow
│   │   ├── nodes.py           # decision + tool calling
│   │
│   ├── tools/
│   │   ├── student_tools.py
│   │   ├── teacher_tools.py
│   │
│   ├── models/
│   │   ├── student.py
│   │   ├── teacher.py
│   │
│   ├── schemas/
│   │   ├── student_schema.py
│   │   ├── teacher_schema.py
│   │
│   ├── services/
│   │   ├── student_service.py
│   │   ├── teacher_service.py
│   │
│   ├── db/
│       ├── session.py
│      
│
├── requirements.txt
├── .env
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/your-username/crud-agent.git
cd crud-agent
```

---

### 2. Create virtual environment

```bash
python -m venv .venv
source .venv/bin/activate   # Linux / Mac
.venv\Scripts\activate      # Windows
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Setup environment variables

Create a `.env` file:

```
GROQ_API_KEY=your_groq_api_key
DATABASE_URL=postgresql://user:password@localhost:5432/db_name
```

---

### 5. Run the server

```bash
uvicorn app.main:app --reload
```

---

## 🧪 API Testing (Postman)

### Endpoint

```
POST /query
```

---

### Sample Request

```json
{
  "user_query": "Add student John age 22"
}
```

---

### Sample Response

```json
{
  "response": "Created student with id 1"
}
```

---

## 🧠 How It Works

1. User sends a natural language query
2. LangGraph agent processes the input
3. LLM decides which tool to call
4. Tool executes database operation via SQLAlchemy
5. Result is returned as response

---

## 🔧 Example Queries

* "Add student John age 22"
* "Create teacher Raj age 40"
* "Get all students"
* "Update student 1 age to 25"
* "Delete teacher 2"

---

## ⚠️ Current Limitations

* No voice interface (planned with LiveKit)
* No MCP-based architecture yet
* Limited multi-step reasoning
* No authentication / authorization

---

## 🚀 Future Improvements

* 🎤 Voice interaction (LiveKit integration)
* 🔗 MCP-based tool architecture
* 🧠 Context-aware memory
* 🔐 Role-based access control
* 📊 Advanced querying & analytics

---

## 💡 Key Learning Outcomes

* Building tool-based AI agents
* Integrating LLMs with backend systems
* Designing modular AI architectures
* Handling real-world CRUD via natural language

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first.

---

