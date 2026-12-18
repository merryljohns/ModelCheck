from functools import lru_cache
from sentence_transformers import SentenceTransformer, util
def check_keywords(response, keywords):
    response = response.lower()

    found = []
    missing = []

    for keyword in keywords:
        if keyword.lower() in response:
            found.append(keyword)
        else:
            missing.append(keyword)

    score = len(found) / len(keywords) * 100 if keywords else 0

    return {
        "passed": len(missing) == 0 and len(keywords) > 0,
        "score": score,
        "found": found,
        "missing": missing
    }

def check_exact_match(response,expected):
    normalized_response=response.strip().lower()
    normalized_expected=expected.strip().lower()
    matched=normalized_response==normalized_expected

    return{
        "passed":matched,
        "score":100 if matched else 0,
        "expected":expected,
        "actual":response
    }
@lru_cache(maxsize=1)
def get_embedding_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

def check_semantic_similarity(response,expected,threshold=0.8):
    model=get_embedding_model()
    sentences=[response,expected]
    embeddings=model.encode(sentences)
    similarity=util.cos_sim(embeddings[0],embeddings[1]).item()
    return{
        "passed":similarity>=threshold,
        "score": round(max(0,min(1,similarity))*100,2),#clamping values in [0,1] and convert to percentage
        "similarity":round(similarity,4),
        "threshold":threshold
    }