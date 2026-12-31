
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


# Knowledge base location
KNOWLEDGE_FILE = (
    Path(__file__).resolve().parent
    / "knowledge"
    / "marketing_knowledge.txt"
)

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Read knowledge base
with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as file:
    knowledge_text = file.read()

# Split knowledge into individual sections
knowledge_chunks = [
    chunk.strip()
    for chunk in knowledge_text.split("\n\n")
    if chunk.strip()
]

# Convert sections into embeddings
embeddings = model.encode(
    knowledge_chunks,
    convert_to_numpy=True,
    normalize_embeddings=True
).astype("float32")

# Create FAISS vector index
dimension = embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)
index.add(embeddings)


def retrieve_context(query: str, top_k: int = 3) -> str:

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    ).astype("float32")

    scores, indices = index.search(
        query_embedding,
        min(top_k, len(knowledge_chunks))
    )

    retrieved_chunks = []

    for idx in indices[0]:
        if idx >= 0:
            retrieved_chunks.append(knowledge_chunks[idx])

    return "\n\n".join(retrieved_chunks)
