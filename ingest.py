from pathlib import Path

import chromadb
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

from chunking import chunk_text

MODEL_NAME = "intfloat/multilingual-e5-small"


def read_pages(path):
    if path.suffix == ".pdf":
        return [page.extract_text() for page in PdfReader(path).pages]
    return [path.read_text(encoding="utf-8")]


def main():
    ids, texts, metadatas = [], [], []
    for path in sorted(Path("policies").iterdir()):
        if path.suffix not in (".txt", ".pdf"):
            continue
        source = path.stem.split("_")[0]
        for page_no, page_text in enumerate(read_pages(path), start=1):
            for i, chunk in enumerate(chunk_text(page_text)):
                ids.append(f"{source}-p{page_no}-c{i}")
                texts.append(chunk)
                metadatas.append({"source": source, "page": page_no})

    model = SentenceTransformer(MODEL_NAME)
    vectors = model.encode(["passage: " + t for t in texts], normalize_embeddings=True)

    client = chromadb.PersistentClient(path="chroma_db")
    if "policies" in [c.name for c in client.list_collections()]:
        client.delete_collection("policies")
    collection = client.create_collection("policies", metadata={"hnsw:space": "cosine"})
    collection.add(ids=ids, documents=texts, metadatas=metadatas, embeddings=vectors.tolist())
    print(f"{collection.count()} chunks saved")


if __name__ == "__main__":
    main()