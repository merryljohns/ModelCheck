from fastapi.testclient import TestClient
from backend.main import app
client=TestClient(app)

def test_home():
    response=client.get("/")
    assert response.status_code==200
    assert response.json()["message"]=="Welcome to ModelCheck!"

def test_evaluate_success():
    data={
        "response":"Paris is the capital of France",
        "keywords": ["Paris","France"]
    }
    response=client.post("/evaluate",json=data)
    assert response.status_code==200
    assert response.json()["passed"]==True
    assert response.json()["score"]==100

def test_evaluation_failure():
    data={
        "response":"London is the capital of France",
        "keywords":["Paris","France"]
    }
    response=client.post("/evaluate",json=data)
    assert response.status_code==200
    assert response.json()["passed"]==False
    assert response.json()["score"]==50

def test_invalid_input():
    data={
        "response":"Hello",
        "keywords":[]
    }
    response=client.post("/evaluate",json=data)
    assert response.status_code==422

def test_exact_match_api():
    response=client.post("/evaluate",json={
        "method":"exact",
        "response":"PARIS",
        "expected":"Paris"
    })
    assert response.status_code==200
    assert response.json()["passed"] is True
    assert response.json()["method"] =="exact"

def test_missing_expected():
    response=client.post("/evaluate", json={
        "method":"exact",
        "response":"Paris"
    })
    assert response.status_code==422
def test_invalid_method():
    response=client.post("/evaluate",json={
        "method":"unknown",
        "response":"Paris"
    })
    assert response.status_code==422

def test_invalid_threshold():
    response=client.post("/evaluate",json={
        "method":"semantic",
        "response":"Paris",
        "expected":"Paris",
        "threshold":1.75
    })
    assert response.status_code==422