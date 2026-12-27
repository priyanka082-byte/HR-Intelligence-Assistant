import sys

import chromadb
from sentence_transformers import SentenceTransformer

from ingest import MODEL_NAME

model = SentenceTransformer(MODEL_NAME)
collection = chromadb.PersistentClient(path="chroma_db").get_collection("policies")


def search(question, k=3):
    vector = model.encode("query: " + question, normalize_embeddings=True)
    result = collection.query(query_embeddings=[vector.tolist()], n_results=k)
    hits = []
    for text, meta, distance in zip(
        result["documents"][0], result["metadatas"][0], result["distances"][0]
    ):
        hits.append({"text": text, "source": meta["source"], "page": meta["page"],
                     "score": round(1 - distance, 3)})
    return hits


if __name__ == "__main__":
    for hit in search(sys.argv[1]):
        print(hit["score"], hit["source"], "page", hit["page"], "|", hit["text"][:90])