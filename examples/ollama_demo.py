import requests
url="http://localhost:11434/api/generate"

payload={
    "model":"qwen2.5:3b",
    "prompt":"""
Question: What is the capital of France?

Answer: London is the capital of France.

Evaluate whether the answer is correct.
Give a score out of 100 and explain your reasoning.
""",
    "stream":False
}
response=requests.post(
    url,
    json=payload,
    timeout=180
)
response.raise_for_status
data=response.json()
print(data["response"])