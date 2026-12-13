from sentence_transformers import SentenceTransformer
from sentence_transformers import util
model=SentenceTransformer("all-MiniLM-L6-v2")

sentences=[
    "The Earth revolves around the Sun.",
    "our planet orbits the Sun"
]
embeddings=model.encode(sentences)
print(embeddings.shape)

similarity=util.cos_sim(
    embeddings[0],
    embeddings[1]
)
print(similarity.item())