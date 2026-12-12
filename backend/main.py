from fastapi import FastAPI
from backend.schemas import EvaluationRequest
from backend.evaluator import check_keywords
app=FastAPI()

@app.get("/")
def home():
  return {"message":"Welcome to ModelCheck!"}

@app.post("/evaluate")
def evaluate(request: EvaluationRequest):
  result=check_keywords(
    request.response,
    request.keywords
  )
  return result