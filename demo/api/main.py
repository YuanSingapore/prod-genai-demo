from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Query(BaseModel):
    question: str

@app.get("/")
async def root():
    return {"message": "GenAI Demo API is running"}

@app.post("/ask")
async def ask(query: Query):
    return {"answer": f"Stub response for: {query.question}", "docs": []}
