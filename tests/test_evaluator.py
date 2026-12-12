from backend.evaluator import check_keywords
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