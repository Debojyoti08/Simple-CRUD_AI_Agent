from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from langchain_core.messages import HumanMessage
from pydantic import BaseModel
from sqlalchemy import inspect, text
from .agent.graph import build_graph
from .db.database import Base, engine
from .db import models
from .db.session import get_db

app = FastAPI(title="CRUD Agent API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

graph = build_graph()

# Create all tables on startup
Base.metadata.create_all(bind=engine)

class QueryRequest(BaseModel):
    user_query: str

@app.post("/query")
def query_agent(request: QueryRequest):
    result = graph.invoke({
        "messages": [HumanMessage(content=request.user_query)]
    })
    return {
        "response": result["messages"][-1].content
    }

@app.get("/tables")
def list_tables():
    """Return all table names in the database."""
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    return {"tables": tables}

@app.get("/tables/{table_name}")
def get_table_rows(table_name: str):
    """Fetch all rows from a given table."""
    inspector = inspect(engine)
    available = inspector.get_table_names()
    if table_name not in available:
        raise HTTPException(status_code=404, detail=f"Table '{table_name}' not found")
    db = next(get_db())
    try:
        result = db.execute(text(f'SELECT * FROM "{table_name}"'))
        columns = list(result.keys())
        rows = [dict(zip(columns, row)) for row in result.fetchall()]
        return {"table": table_name, "columns": columns, "rows": rows}
    finally:
        db.close()