from fastapi import FastAPI
from backend.schemas import EvaluationRequest
from backend.evaluator import (
  check_keywords,
  check_exact_match,
  check_semantic_similarity
  )
app=FastAPI()

@app.get("/")
def home():
  return {"message":"Welcome to ModelCheck!"}

@app.post("/evaluate")
def evaluate(request: EvaluationRequest):
  if request.method=="keyword":
    result=check_keywords(
      request.response,
      request.keywords
    )
  elif request.method=="exact":
    result=check_exact_match(
      request.response,
      request.expected
    )
  else:
    result = check_semantic_similarity(
      request.response,
      request.expected,
      request.threshold
    )
  return{
    "method": request.method,
    **result #unpacks a dict

  }