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
if __name__ == "__main__":
    result = check_keywords(
        "London is the capital of France",
        ["Paris", "France"]
    )

    print(result)