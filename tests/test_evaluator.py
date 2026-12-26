from backend.evaluator import check_keywords,check_exact_match
from unittest.mock import patch
from backend.evaluator import check_semantic_similarity
def test_all_keywords_found():
    result=check_keywords(
        "Paris is the capital of France",
        ["Paris","France"]
    )
    assert result["passed"]==True
    assert result["score"]==100
    assert result["missing"]==[]

def test_missing_keyword():
    result=check_keywords(
        "London is the capital of France",
        ["Paris","France"]
    )
    assert result["passed"]==False
    assert result["score"]==50
    assert result["missing"]==["Paris"]

def test_case_insensitive():
    result=check_keywords(
        "PARIS",
        ["paris"]
    )
    assert result["passed"]==True

def test_no_keywords_found():
    result=check_keywords(
        "Hello world",
        ["Paris","False"]
    )
    assert result["passed"]==False
    assert result["score"]==0
    assert result["found"]==[]

def test_empty_keywords():
    result=check_keywords("Hello",[])
    assert result["passed"]==False
    assert result["score"]==0

def test_exact_match_success():
    result=check_exact_match("Paris","Paris")
    assert result["passed"] is True
    assert result["score"]==100

def test_exact_match_failure():
    result=check_exact_match("London","Paris")
    assert result["passed"] is False
    assert result["score"] == 0

def test_exact_match_case_insensitive():
    result=check_exact_match("PARIS","paris")
    assert result["passed"] is True

def test_exact_match_whitespace():
    result=check_exact_match(" Paris ","Paris")
    assert result["passed"] is True

def test_exact_match_partial():
    result=check_exact_match("42","4")
    assert result["passed"] is False

def test_semantic_similarity_success():
    with patch("backend.evaluator.get_embedding_model"):#mocking, with ensures og component restored after testing
        with patch("backend.evaluator.util.cos_sim") as mock_sim:
            mock_sim.return_value.item.return_value=0.9
            result=check_semantic_similarity(
                "Our planet orbits the Sun",
                "Earth revolves around the Sun"
            )
            assert result["passed"] is True
            assert result["score"]==90

def test_semantic_similarity_failure():
    with patch("backend.evaluator.get_embedding_model"):
        with patch("backend.evaluator.util.cos_sim") as mock_sim:
            mock_sim.return_value.item.return_value=0.4
            result=check_semantic_similarity(
                "i love apples",
                "earth is pretty",
                0.8
                
            )
            assert result["passed"] is False
            assert result["score"]==40
def test_semantic_custom_threshold():
    with patch("backend.evaluator.get_embedding_model"):
        with patch("backend.evaluator.util.cos_sim") as mock_sim:
            mock_sim.return_value.item.return_value=0.7
            result=check_semantic_similarity(
                "i love apples",
                "earth is pretty",
                0.6
                
            )
            assert result["passed"] is True
            assert result["score"]==70
def test_semantic_negative_similarity():
    with patch("backend.evaluator.get_embedding_model"):
        with patch("backend.evaluator.util.cos_sim") as mock_sim:
            mock_sim.return_value.item.return_value=-0.2
            result=check_semantic_similarity(
                "i love apples",
                "earth is pretty",
                0.8
                
            )
            assert result["passed"] is False
            assert result["score"]==0

